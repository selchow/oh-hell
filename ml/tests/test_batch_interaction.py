import json
import pytest

from train_batch_interaction import PAIRS, START, TABLES, contrast


def test_interaction_uses_matched_outside_deals(tmp_path):
    for name, delta in zip(PAIRS, (5, 2, -1)):
        (tmp_path/name).mkdir()
        with (tmp_path/name/"0.jsonl").open("w") as f:
            for i in (0, 1):
                for table in [*TABLES, "Direct"]:
                    value = 100 if table == "Direct" else delta+i
                    print(json.dumps(dict(panel=table, seed=START+i,
                                          A=dict(points=75+value), B=dict(points=75))), file=f)
    result = contrast(tmp_path, count=2, seeds=(55,))
    assert result["four"]["by_deal"]["mean"] == 5.5
    assert result["interaction"]["by_seed"][55] == 3
    assert result["baseline"]["by_deal"]["mean"] == -.5
    with pytest.raises(ValueError):
        contrast(tmp_path, count=3, seeds=(55,))
