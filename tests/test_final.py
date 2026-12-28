import csv, json
from pathlib import Path
from fsr_trsi.p09 import run


def test_evidence():
    assert next(run({}, 2))[1] >= 24
    assert (
        len(list(csv.DictReader(open("research/HYPOTHESIS_EVALUATION_MATRIX.csv"))))
        == 16
    )
    for x in csv.DictReader(open("research/EXPERIMENT_REGISTRY.csv")):
        m = json.loads(Path(x["manifest"]).read_text())
        assert x["id"] in {r["id"] for r in json.loads(Path(m["dataset"]).read_text())}


def test_documents():
    for k in range(10):
        base = Path(f"reports/phase_{k:02}/PHASE_{k:02}_REPORT")
        assert base.with_suffix(".md").read_text().count("## ") == 34
        assert base.with_suffix(".pdf").read_bytes().startswith(b"%PDF")
        assert "dir=rtl" in base.with_suffix(".html").read_text()
    assert "RQ24" in Path("reports/final/FINAL_RESEARCH_REPORT.md").read_text()
