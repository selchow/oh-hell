"""Identity shortcuts for the equal-width hidden layers of MaskablePPO."""
from torch import nn
from sb3_contrib.common.maskable.policies import MaskableActorCriticPolicy


class ResidualPair(nn.Module):
    def __init__(self, *layers):
        super().__init__()
        self.layers = nn.Sequential(*layers)

    def forward(self, x):
        return x + self.layers(x)


def add_shortcuts(net: nn.Sequential) -> nn.Sequential:
    # SB3 emits alternating Linear and activation modules. Keep the input
    # projection and any unpaired final layer plain. Reuse every parameter
    # in its original order so initial weights match the plain control.
    layers = list(net.children())
    if len(layers) < 6 or len(layers) % 2:
        raise ValueError("Residual networks require at least three hidden layers")
    width = layers[0].out_features
    if any((m.in_features, m.out_features) != (width, width) for m in layers[2::2]):
        raise ValueError("Residual layers must have equal width")
    result = layers[:2]
    for i in range(2, len(layers), 4):
        group = layers[i:i+4]
        if len(group) == 4:
            result.append(ResidualPair(*group))
        else:
            result.extend(group)
    return nn.Sequential(*result)


class ResidualPolicy(MaskableActorCriticPolicy):
    def _build_mlp_extractor(self) -> None:
        super()._build_mlp_extractor()
        mlp = self.mlp_extractor
        mlp.policy_net = add_shortcuts(mlp.policy_net)
        mlp.value_net = add_shortcuts(mlp.value_net)
