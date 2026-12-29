"""Generate one phase. Alternate modes use separate trees."""

from pathlib import Path
import argparse, importlib, json, time, platform, hashlib, csv
import matplotlib.pyplot as plt
import numpy as np

parser = argparse.ArgumentParser()
parser.add_argument("phase", type=int)
parser.add_argument(
    "--mode", choices=["QUICK", "STANDARD", "EXTENDED"], default="STANDARD"
)
parser.add_argument("--config")
args = parser.parse_args()
k = f"{args.phase:02}"
config = json.loads(Path(args.config or f"configs/{k}.json").read_text())
# Reproduce the frozen figures and manifests with the exact archived sources.
# Alternative runs go to build/ and use the revised estimators.
baseline = args.mode == "STANDARD" and not args.config and k in ("02", "05")
module = importlib.import_module(("fsr_trsi.v1.p" if baseline else "fsr_trsi.p") + k)
root = (
    Path(".")
    if args.mode == "STANDARD" and not args.config
    else Path("build") / args.mode
)


def write(name, obj):
    p = root / name
    p.parent.mkdir(parents=True, exist_ok=True)
    s = json.dumps(
        obj, ensure_ascii=False, allow_nan=False, default=lambda a: a.tolist()
    )
    if (
        p.exists()
        and p.read_text() != s
        and root == Path(".")
        and name.startswith("data/raw")
    ):
        raise ValueError("archive existing data before replacement")
    p.write_text(s)
    return p


t = time.perf_counter()
rows = list(module.run(config, {"QUICK": 1, "STANDARD": 2, "EXTENDED": 4}[args.mode]))
duration = time.perf_counter() - t
assert len(rows) == len(config["cases"])
raw = []
summary = []
for i, (case, (metric, value, data)) in enumerate(zip(config["cases"], rows), 1):
    r = dict(id=f"EXP-{k}-{i:03}", case=case, metric=metric, value=float(value))
    summary.append(r)
    raw.append(dict(**r, data=data))
p = write(f"data/raw/{k}.json", raw)
write(f"results/phase_{k}/summary.json", summary)
plt.rcParams["svg.hashsalt"] = "FSR-TRSI"
fig, ax = plt.subplots(1, 2, figsize=(11, 4), layout="constrained")
module.plot(ax, raw)
for j, a in enumerate(ax):
    a.grid(alpha=0.2)
    a.set_title(f"Fig {k}{'ab'[j]} · " + a.get_title(), fontsize=10)
    if a.get_legend_handles_labels()[0]:
        a.legend(fontsize=8)
(root / "figures").mkdir(exist_ok=True)
for ext in ("png", "svg"):
    fig.savefig(
        root / f"figures/{k}.{ext}",
        dpi=165,
        metadata={"Date": None} if ext == "svg" else {},
    )
manifest = dict(
    phase=k,
    mode=args.mode,
    config=config,
    seconds=duration,
    python=platform.python_version(),
    numpy=np.__version__,
    platform=platform.system(),
    source=hashlib.sha256(Path(module.__file__).read_bytes()).hexdigest(),
    dataset=str(p.relative_to(root)),
    size=p.stat().st_size,
    sha256=hashlib.sha256(p.read_bytes()).hexdigest(),
    command=f"python scripts/run.py {args.phase} --mode {args.mode}",
)
mf = root / f"data/manifests/{k}.json"
if not mf.exists() or root != Path("."):
    write(f"data/manifests/{k}.json", manifest)
if root == Path("."):
    with open("research/EXPERIMENT_REGISTRY.csv", "w") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(
            ["id", "case", "metric", "value", "questions", "hypotheses", "manifest"]
        )
        for m in sorted(Path("data/manifests").glob("*.json")):
            c = json.loads(m.read_text())
            for r in json.loads(Path(c["dataset"]).read_text()):
                w.writerow(
                    [r[x] for x in ("id", "case", "metric", "value")]
                    + [c["config"]["questions"], c["config"]["hypotheses"], m]
                )
for r in summary:
    print(r["case"], r["metric"], round(r["value"], 9))
