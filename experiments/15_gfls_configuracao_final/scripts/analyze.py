"""Fase 15: resumo da GLS calibrada com e sem GFLS (grava results/summary.md).

    python3 experiments/15_gfls_configuracao_final/scripts/analyze.py
"""
import csv
from collections import defaultdict
from pathlib import Path

RESULTS = Path(__file__).resolve().parents[1] / "results"


def load(name):
    by = defaultdict(list)
    for row in csv.DictReader(open(RESULTS / name)):
        by[int(row["instance"])].append(row)
    return by


def stats(by):
    runs = [r for v in by.values() for r in v]
    return {
        "inst": sum(any(int(r["reached_optimal"]) for r in v) for v in by.values()),
        "runs": sum(int(r["reached_optimal"]) for r in runs),
        "total": len(runs),
        "gap": sum(float(r["gap_pct"]) for r in runs) / len(runs),
        "time": sum(float(r["elapsed_ms"]) for r in runs) / len(runs) / 1000,
    }


def br(x, d=2):
    return f"{x:.{d}f}".replace(".", ",")


on, off = load("ref_0.55s_gfls1.csv"), load("ref_0.55s_gfls0.csv")
s1, s0 = stats(on), stats(off)
better, worse, diff = 0, 0, []
for i in sorted(on):
    c1 = sum(float(r["cost"]) for r in on[i]) / len(on[i])
    c0 = sum(float(r["cost"]) for r in off[i]) / len(off[i])
    if c1 < c0 - 1e-9:
        better += 1
        diff.append((i, c0, c1))
    elif c1 > c0 + 1e-9:
        worse += 1
        diff.append((i, c0, c1))
same = len(on) - better - worse

lines = [
    "# Fase 15 — GFLS na configuração calibrada",
    "",
    "94 instâncias de referência, 3 execuções de 0,55 s, configuração do irace "
    "(α = 0,997, R = 79, até 3 features, SUBST e arrependimento ligados).",
    "",
    "| | Com GFLS | Sem GFLS |",
    "|---|---:|---:|",
    f"| Instâncias no ótimo (≥1 exec.) | {s1['inst']}/94 | {s0['inst']}/94 |",
    f"| Execuções no ótimo | {s1['runs']}/{s1['total']} | {s0['runs']}/{s0['total']} |",
    f"| Gap médio (%) | {br(s1['gap'])} | {br(s0['gap'])} |",
    f"| Tempo médio (s) | {br(s1['time'], 3)} | {br(s0['time'], 3)} |",
    "",
    f"Custo médio por instância, com GFLS contra sem: melhor {better} / igual {same} / pior {worse}.",
    "",
]
if diff:
    lines += ["| Instância | Sem GFLS | Com GFLS |", "|---:|---:|---:|"]
    lines += [f"| {i} | {br(c0)} | {br(c1)} |" for i, c0, c1 in diff]
(RESULTS / "summary.md").write_text("\n".join(lines) + "\n")
print("\n".join(lines))
