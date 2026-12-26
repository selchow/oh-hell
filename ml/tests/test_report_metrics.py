import pytest

from report_metrics import outcome_table


def sample(seed, win, exact):
    row = dict(score=dict(mean=81.5), win_share=dict(mean=win),
               rounds=dict(exact=exact), paired_win_share=dict(mean=0))
    return dict(training_seed=seed, tournaments={"v3a": {"d3": row}})


def test_show_absolute_share_and_bid_accuracy_across_seeds():
    rows = [sample(1, .25, .68), sample(2, .50, .72)]
    lines = outcome_table(rows, {"d3": "Three"})
    assert "| v3a | Three | 81.50 | 37.50% | 70.00% |" in lines


def test_reject_repeated_seed_or_missing_lineup():
    first = sample(1, .25, .68)
    with pytest.raises(ValueError):
        outcome_table([first, first])
    with pytest.raises(ValueError):
        outcome_table([first, dict(training_seed=2, tournaments={})])
