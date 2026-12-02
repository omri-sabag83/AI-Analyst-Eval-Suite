"""Agreement between the human grader and LLM graders A and B (Pt. III, step 4).

Reads calibration/comparison_*.csv, writes calibration/agreement_*.csv.
Usage: python runner/judge_agreement.py
"""
import pandas as pd
from common import ROOT

CAL = ROOT / "calibration"
PAIRS = [("human", "A"), ("human", "B"), ("A", "B")]
DIMS = ["correctness", "trap_avoidance", "calibration"]


def kappa(x, y, cats, weight=None):
    """Cohen's kappa. weight=None: exact match. weight='linear': partial credit for near misses."""
    n, k = len(x), len(cats)
    w = [[(0 if i == j else 1) if weight is None else abs(i - j) / (k - 1) for j in range(k)] for i in range(k)]
    ix = {c: i for i, c in enumerate(cats)}
    obs = sum(w[ix[a]][ix[b]] for a, b in zip(x, y)) / n
    exp = sum(w[ix[a]][ix[b]] for a in x for b in y) / n**2
    return None if exp == 0 else round(1 - obs / exp, 3)


d = pd.read_csv(CAL / "comparison_dimensions.csv")
g = pd.read_csv(CAL / "comparison_gates.csv", keep_default_na=False)
S = d[d.dimension.isin(DIMS)].pivot(index=["dimension", "label"], columns="grader", values="score")
G = g.pivot(index=["gate", "label"], columns="grader", values="verdict")
R = d[d.dimension == "rigor_pct"].pivot(index="label", columns="grader", values="score")

rows = []
for a, b in PAIRS:
    for dim in DIMS + ["all three"]:
        t = S if dim == "all three" else S.loc[dim]
        x, y = list(t[a].astype(int)), list(t[b].astype(int))
        rows.append(dict(pair=f"{a} vs {b}", dimension=dim, n=len(x), exact=sum(i == j for i, j in zip(x, y)),
                         within1=sum(abs(i - j) <= 1 for i, j in zip(x, y)),
                         first_higher=sum(i > j for i, j in zip(x, y)), first_lower=sum(i < j for i, j in zip(x, y)),
                         mean_first=round(sum(x) / len(x), 2), mean_second=round(sum(y) / len(y), 2),
                         kappa=kappa(x, y, [0, 1, 2, 3]), kappa_linear=kappa(x, y, [0, 1, 2, 3], "linear")))
A1 = pd.DataFrame(rows); A1.to_csv(CAL / "agreement_scores.csv", index=False)

V = ["PASS", "FIX", "N/A"]
rows = []
for a, b in PAIRS:
    for gate in [*range(1, 15), "all"]:
        t = G if gate == "all" else G.loc[gate]
        x, y = list(t[a]), list(t[b])
        c = {f"{i}->{j}": sum(p == i and q == j for p, q in zip(x, y)) for i in V for j in V if i != j}
        rows.append(dict(pair=f"{a} vs {b}", gate=gate, n=len(x), exact=sum(p == q for p, q in zip(x, y)),
                         kappa=kappa(x, y, V), **c))
A2 = pd.DataFrame(rows); A2.to_csv(CAL / "agreement_gates.csv", index=False)
R.round(4).to_csv(CAL / "agreement_rigor_pct.csv")

if __name__ == "__main__":
    print(A1.to_string(index=False)); print(A2[A2.gate == "all"].to_string(index=False))
    print(A2[A2.pair == "human vs A"].iloc[:, :6].to_string(index=False))
    print(R.mean().round(3).to_string()); print((R.human >= R[["A", "B"]].max(axis=1)).sum(), "of 12 human >= both")
    print(G.apply(pd.Series.value_counts).to_string())
