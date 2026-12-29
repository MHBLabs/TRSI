import json, hashlib
from pathlib import Path
from fsr_trsi.p08 import run


def test_bench():
    vals = [v for _, v, _ in run({}, 2)]
    assert vals[0] < 1e-7 and 3.9 < vals[1] < 4.1 and vals[2:] == [0, 0, 0]


def test_data():
    for p in Path("data/manifests").glob("*.json"):
        m = json.loads(p.read_text())
        assert (
            hashlib.sha256(Path(m["dataset"]).read_bytes()).hexdigest() == m["sha256"]
        )
        base = Path("src/fsr_trsi")
        if p.stem in ("02", "05"):
            base /= "v1"
        assert hashlib.sha256((base / f"p{p.stem}.py").read_bytes()).hexdigest() == m["source"]
        assert len(json.loads(Path(m["dataset"]).read_text())) == len(
            m["config"]["cases"]
        )


def test_database():
    import sqlite3, runpy, csv

    d = sqlite3.connect(":memory:")
    runpy.run_path("scripts/database.py")["rebuild"](d)
    t = sqlite3.connect(":memory:")
    t.executescript("\n".join(d.iterdump()))
    assert t.execute("select count(*) from records where kind='runs'").fetchone()[
        0
    ] == len(list(csv.DictReader(open("research/EXPERIMENT_REGISTRY.csv"))))


def test_physical_template(tmp_path):
    import runpy

    f = tmp_path / "fixture.csv"
    f.write_text("t,f,r\n0,0,2\n1,1,1\n2,2,0")
    assert runpy.run_path("scripts/physical.py")["analyze"](f)["rmse"] == 0
