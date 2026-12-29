"""Rebuild local SQLite from versioned records or import a trusted local SQL dump."""

import sqlite3, json, csv, sys
from pathlib import Path


def rebuild(db):
    db.execute(
        "create table records(kind text,id text,payload text,primary key(kind,id))"
    )

    def put(kind, key, data):
        db.execute(
            "insert into records values (?,?,?)",
            (kind, key, json.dumps(data, ensure_ascii=False)),
        )

    put("projects", "FSR-TRSI", {"version": 2})
    for p in Path("research").glob("*.csv"):
        for i, r in enumerate(csv.DictReader(p.open())):
            put(p.stem, str(i), r)
    for p in Path("data/manifests").glob("*.json"):
        m = json.loads(p.read_text())
        k = p.stem
        put("phases", k, m)
        put("configurations", k, m["config"])
        put("software", k, [m["python"], m["numpy"], m["source"]])
        folder = "v1/" if k in ("02", "05") else ""
        put("models", k, f"src/fsr_trsi/{folder}p{k}.py")
        for r in json.loads(Path(m["dataset"]).read_text()):
            id = r["id"]
            put("runs", id, dict(phase=k, case=r["case"], mode=m["mode"]))
            put("measurements", id, r)
            if k == "03":
                put("snapshots", id, r["data"]["state"])
            if k == "04":
                put("observers", id, r["data"]["trials"])
                put("memory", id, [a[7:] for a in r["data"]["trials"]])
            if k == "02":
                put("initial", id, r["data"]["F"][0])
                put("methods", id, r["data"]["sweep"])
            if k == "08":
                put("validation", id, r["value"])
    for pattern, key in [("reports/**/*.pdf", "reports"), ("figures/*.png", "figures")]:
        for p in Path(".").glob(pattern):
            put(key, p.stem, str(p))
    db.commit()


if __name__ == "__main__":
    Path("build").mkdir(exist_ok=True)
    db = sqlite3.connect(":memory:")
    if len(sys.argv) > 1:
        db.executescript(Path(sys.argv[1]).read_text())
    else:
        rebuild(db)
    db.backup(sqlite3.connect("build/research.sqlite"))
    Path("build/export.sql").write_text("\n".join(db.iterdump()))
    print(db.execute("select count(*) from records where kind='runs'").fetchone())
