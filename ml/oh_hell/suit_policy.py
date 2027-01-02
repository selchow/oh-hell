"""V4: side-suit invariant bids/value and equivariant card logits."""
from functools import partial
from math import sqrt

import torch
from torch import nn
from sb3_contrib.common.maskable.policies import MaskableActorCriticPolicy

from oh_hell import encoding as e


def suit_indices():
    # Each row describes one suit. Canonical suit 0 is always trump.
    blocks = (e.SLICE_MY_HAND, e.SLICE_TRUMP_CARD, e.SLICE_PLAYED_CARDS,
              e.SLICE_TRICK_LEFT, e.SLICE_TRICK_ACROSS, e.SLICE_TRICK_RIGHT,
              e.SLICE_BEATS_TRICK, e.SLICE_BOSS_CARDS)
    return torch.cat([
        *(torch.arange(b.start, b.stop).reshape(4, 13) for b in blocks),
        torch.arange(e.SLICE_LEAD_SUIT.start, e.SLICE_LEAD_SUIT.stop).reshape(4, 1),
        torch.arange(e.OBS_SIZE, e.VOID_OBS_SIZE).reshape(3, 4).T,
    ], dim=1)


class SuitTrunk(nn.Module):
    in_features = e.VOID_OBS_SIZE

    def __init__(self, widths, actor, suit_width, card_width, suit_depth, suit_max=False, card_depth=1):
        super().__init__()
        self.actor = actor
        self.suit_max = suit_max
        idx = suit_indices()
        self.register_buffer("indices", idx)
        self.register_buffer("globals_idx", torch.cat((
            torch.arange(e.SLICE_MY_HAND.start), torch.arange(e.SLICE_BIDS.start, e.OBS_SIZE))))
        encoder = [nn.Linear(idx.size(1), suit_width), nn.Tanh()]
        for _ in range(1, suit_depth):
            encoder.extend((nn.Linear(suit_width, suit_width), nn.Tanh()))
        self.encoder = nn.Sequential(*encoder)
        size = (3 if suit_max else 2) * suit_width + self.globals_idx.numel()
        layers = []
        for width in widths:
            layers.extend((nn.Linear(size, width), nn.Tanh()))
            size = width
        self.strategy = nn.Sequential(*layers)
        if actor:
            self.local = nn.Linear(suit_width, card_width, bias=False)
            self.context = nn.Linear(size, card_width)
            self.refine = nn.Sequential(*[
                layer for _ in range(1, card_depth)
                for layer in (nn.Linear(card_width, card_width), nn.Tanh())
            ])
            self.trump_bias = nn.Parameter(torch.zeros(1, card_width))

    def forward(self, obs):
        suits = self.encoder(obs[..., self.indices])
        trump = suits[..., 0, :]
        sides = suits[..., 1:, :]
        side = sides.sum(dim=-2)
        if self.suit_max:
            side = torch.cat((side, sides.amax(dim=-2)), dim=-1)
        state = self.strategy(torch.cat((trump, side, obs[..., self.globals_idx]), dim=-1))
        if not self.actor:
            return state
        # Combine local and global information before scoring each suit's ranks.
        local = self.local(suits)
        local = torch.cat((local[..., :1, :] + self.trump_bias, local[..., 1:, :]), dim=-2)
        cards = torch.tanh(local + self.context(state).unsqueeze(-2))
        return state, self.refine(cards)


class SuitHeads(nn.Module):
    def __init__(self, width, card_width):
        super().__init__()
        self.cards = nn.Linear(card_width, 13)
        self.bids = nn.Linear(width, e.NUM_BID_ACTIONS)

    def forward(self, latent):
        state, cards = latent
        return torch.cat((self.cards(cards).flatten(-2), self.bids(state)), dim=-1)


class SuitExtractor(nn.Module):
    def __init__(self, arch, suit_width, card_width, suit_depth, suit_max=False, card_depth=1):
        super().__init__()
        self.policy_net = SuitTrunk(arch["pi"], True, suit_width, card_width, suit_depth, suit_max, card_depth)
        self.value_net = SuitTrunk(arch["vf"], False, suit_width, card_width, suit_depth, suit_max)

    def forward_actor(self, obs):
        return self.policy_net(obs)

    def forward_critic(self, obs):
        return self.value_net(obs)

    def forward(self, obs):
        return self.forward_actor(obs), self.forward_critic(obs)


class SuitPolicy(MaskableActorCriticPolicy):
    bid_entropy_scale = 1.0

    def evaluate_actions(self, obs, actions, action_masks=None):
        values, log_prob, entropy = super().evaluate_actions(obs, actions, action_masks)
        # MaskablePPO multiplies the batch mean by the play coefficient.
        # Only weight per-example entropy here. Sampling and logits stay untouched.
        if self.bid_entropy_scale != 1.0:
            bidding = obs[:, e.IDX_PHASE] < 0.5
            entropy = torch.where(bidding, entropy * self.bid_entropy_scale, entropy)
        return values, log_prob, entropy

    def __init__(self, *args, suit_width=64, card_width=128, suit_depth=1, suit_max=False, card_depth=1, **kwargs):
        if card_depth < 1:
            raise ValueError("Card depth must be positive")
        self.card_depth = card_depth
        if suit_depth < 1:
            raise ValueError("Suit depth must be positive")
        self.suit_depth = suit_depth
        self.suit_max = suit_max
        self.suit_width = suit_width
        self.card_width = card_width
        super().__init__(*args, **kwargs)

    def _get_constructor_parameters(self):
        return dict(super()._get_constructor_parameters(), suit_width=self.suit_width,
                    card_width=self.card_width, card_depth=self.card_depth, suit_depth=self.suit_depth, suit_max=self.suit_max)

    def _build(self, lr_schedule):
        if self.features_dim != e.VOID_OBS_SIZE or self.action_space.n != e.ACTION_SPACE_SIZE:
            raise ValueError("V4 expects 475 features and 63 actions")
        self.mlp_extractor = SuitExtractor(self.net_arch, self.suit_width, self.card_width, self.suit_depth, self.suit_max, self.card_depth)
        self.action_net = SuitHeads(self.net_arch["pi"][-1], self.card_width)
        self.value_net = nn.Linear(self.net_arch["vf"][-1], 1)
        if self.ortho_init:
            for module, gain in ((self.mlp_extractor, sqrt(2)), (self.action_net, .01), (self.value_net, 1)):
                module.apply(partial(self.init_weights, gain=gain))
        self.optimizer = self.optimizer_class(self.parameters(), lr=lr_schedule(1), **self.optimizer_kwargs)
