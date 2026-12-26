"""Time actual full-round searches for one seat across ten-round matches."""
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from time import perf_counter

from evaluate import load
from evaluate_suit_average import SuitAverage
from oh_hell.evaluation import OnnxAgent, play
from oh_hell.lookahead import Lookahead


class TimedSearch(Lookahead):
    def choose(self, view, rng):
        before = self.seconds
        card = super().choose(view, rng)
        if self.seconds > before:
            self.rows.append(dict(left=len(view.hands[view.current_player]),
                                  legal=len(view.legal_cards()), seconds=self.seconds-before))
        return card


def profile(seed):
    hashes = {}
    base = load(f"checkpoints/depth60/d3-{seed}/model_60000000.onnx", hashes)
    opponent = load("v3a-20m", hashes)
    reference = json.loads(Path(f"results/lookahead-64/{seed}.json").read_text())
    if hashes != reference["sha256"]:
        raise ValueError("Changed frozen models")
    agent = TimedSearch(OnnxAgent(SuitAverage(base.policy)), opponent, samples=64, max_cards=10)
    matches = []
    for i in range(8):
        agent.rows = []
        start = perf_counter()
        play(agent, opponent, 1_280_000 + i, i % 4)
        matches.append(dict(deal=1_280_000+i, seat=i % 4, seconds=perf_counter()-start,
                            decisions=agent.rows))
        print(seed, i, matches[-1]["seconds"], flush=True)
    return dict(seed=seed, sha256=hashes, samples=agent.samples, matches=matches)


if __name__ == "__main__":
    path = Path("results/lookahead-full-timing.json")
    if path.exists():
        raise FileExistsError(path)
    with ProcessPoolExecutor(max_workers=2) as pool:
        reports = list(pool.map(profile, (63, 64)))
    with path.open("x") as out:
        json.dump(reports, out, indent=2)
