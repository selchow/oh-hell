"""Measure independent CPU self-play trainers, synchronizing after warmup."""
import argparse
from contextlib import redirect_stdout
import hashlib
import json
import multiprocessing as mp
from pathlib import Path
import tempfile
import time

BATCH = 8192


def worker(seed, directory, batches, barrier):
    from train import MaskablePPO, parse_args, train

    class TimedPPO(MaskablePPO):
        def train(self):
            super().train()
            if self.num_timesteps == BATCH:
                barrier.wait(timeout=120)
                self.start = time.perf_counter()
            self.end = time.perf_counter()

    root = Path(directory)
    args = parse_args(["--include-voids", "--seed", str(seed), "--eval-rounds", "1",
                       "--timesteps", str((batches + 1) * BATCH), "--snapshot-every", str(BATCH),
                       "--eval-every", str((batches + 2) * BATCH),
                       "--save-path", str(root / f"{seed}.zip")])
    with (root / f"{seed}.log").open("w") as log, redirect_stdout(log):
        model = train(args, TimedPPO)
    digest = hashlib.sha256()
    for tensor in model.policy.state_dict().values():
        digest.update(tensor.cpu().numpy().tobytes())
    data = dict(seed=seed, start=model.start, end=model.end, sha256=digest.hexdigest())
    (root / f"{seed}.json").write_text(json.dumps(data))


def measure(count, batches):
    ctx = mp.get_context("spawn")
    barrier = ctx.Barrier(count)
    with tempfile.TemporaryDirectory() as directory:
        seeds = range(42, 42 + count)
        jobs = [ctx.Process(target=worker, args=(s, directory, batches, barrier)) for s in seeds]
        try:
            for job in jobs:
                job.start()
            for job in jobs:
                job.join()
                if job.exitcode:
                    raise RuntimeError(f"Trainer exited with {job.exitcode}")
        finally:
            for job in jobs:
                if job.is_alive():
                    job.terminate()
                    job.join()
        rows = [json.loads((Path(directory) / f"{s}.json").read_text()) for s in seeds]
    elapsed = max(r["end"] for r in rows) - min(r["start"] for r in rows)
    for r in rows:
        r["seconds"] = r.pop("end") - r.pop("start")
    return dict(jobs=count, seconds=elapsed, steps_per_second=count*batches*BATCH/elapsed, runs=rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, nargs="+", default=[1, 2, 4, 6])
    parser.add_argument("--batches", type=int, default=10)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if min(args.jobs) < 1 or args.batches < 1:
        parser.error("Specify positive job and batch counts")
    with args.output.open("x") as out:
        for n in args.jobs:
            result = measure(n, args.batches)
            result["steps_per_job"] = args.batches * BATCH
            print(json.dumps(result), file=out, flush=True)
            print(f"{n} jobs: {result['steps_per_second']:.0f} total steps/s in {result['seconds']:.2f}s", flush=True)
