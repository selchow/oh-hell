"""Retest the same nominated alternatives with a different continuation."""
import argparse
import json
from pathlib import Path

from evaluate import load
from oh_hell.discovery import compare, paired_p


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--continuation", required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--samples", type=int, default=2000)
    args = parser.parse_args()
    data = args.folder
    protocol = json.loads((data/"protocol.json").read_text())
    cases = json.loads((data/"bank.json").read_text())["cases"]
    nominees = json.loads((data/"confirm.json").read_text())
    hashes = {}
    agent = load(protocol["model"], hashes)
    if hashes[protocol["model"]] != protocol["sha256"][protocol["model"]]:
        raise ValueError("The original model has changed")
    follow = load(args.continuation, hashes)
    if not hasattr(follow, "probabilities"):
        parser.error("Choose an ONNX continuation")
    results = []
    for nominee in nominees:
        i = nominee["id"]
        row = compare(cases[i], agent, follow, args.samples,
                      f"{protocol['seed']}/recheck/{i}", nominee["challenger"])
        row["adjusted_p"] = min(1, paired_p(row) * len(nominees))
        results.append(row)
    with args.output.open("x") as out:
        json.dump(dict(continuation=args.continuation, sha256=hashes,
                       samples=args.samples, rows=results), out)


if __name__ == "__main__":
    main()
