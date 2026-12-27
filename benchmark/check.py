"""Recompute the historical pass rates and paired intervals. Standard library only."""
import csv
import json
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent


def paired_interval(changes, repeats):
    """Exact percentile bootstrap over tasks. Each draw keeps all seeds together."""
    hist = Counter(changes)
    freq = {0: 1}
    for _ in changes:
        nxt = defaultdict(int)
        for subtotal, ways in freq.items():
            for change, count in hist.items():
                nxt[subtotal + change] += ways * count
        freq = nxt
    draws = len(changes) ** len(changes)
    assert sum(freq.values()) == draws

    def percentile(per_thousand):
        cumulative = 0
        for value in sorted(freq):
            cumulative += freq[value]
            if cumulative * 1000 >= draws * per_thousand:
                return 100 * value / (len(changes) * repeats)

    return percentile(25), percentile(975)


def main():
    experiment = json.loads((HERE / "tasks.json").read_text(encoding="utf-8"))
    tasks, seeds = experiment["tasks"], experiment["seeds"]
    assert len(tasks) == 30 and seeds == [41, 73, 107]
    assert all(len(task["tests"]) == 6 for task in tasks.values())
    with (HERE / "scores.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 540
    scores = {}
    for row in rows:
        key = row["model"], row["task"], int(row["seed"]), row["arm"]
        assert key not in scores, ("duplicate", key)
        passed = int(row["cases_passed"])
        assert 0 <= passed <= 6 and int(row["pass"]) == int(passed == 6), key
        scores[key] = int(passed == 6)

    for name, spec in zip(("Qwen3.5-4B", "Gemma-3-4B-IT"), experiment["models"]):
        expected = set(product([name], tasks, seeds, spec["arms"]))
        assert expected == {key for key in scores if key[0] == name}
        n = len(tasks) * len(seeds)
        print(name)
        for arm in spec["arms"]:
            wins = sum(scores[name, task, seed, arm] for task in tasks for seed in seeds)
            print(f"  {arm:8} {wins:2}/{n}  {100 * wins / n:5.2f}%")
        changes = [
            sum(scores[name, task, seed, "skill"] - scores[name, task, seed, "raw"]
                for seed in seeds)
            for task in tasks
        ]
        lo, hi = paired_interval(changes, len(seeds))
        print(f"  Difference {100 * sum(changes) / n:+.2f} pp, 95% interval [{lo:.2f}, {hi:.2f}]")
        print("  Tasks improved / tied / declined",
              sum(d > 0 for d in changes), changes.count(0), sum(d < 0 for d in changes))


if __name__ == "__main__":
    main()
