from pathlib import Path
import csv, json


def read(name):
    return list(csv.DictReader(open("research/" + name + ".csv")))


def lines(name):
    return Path("research/" + name + ".txt").read_text().splitlines()


def write(name, rows):
    with open("research/" + name + ".csv", "w") as f:
        w = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


status = dict(
    C="CONTRADICTED",
    S="SUPPORTED_WITHIN_TESTED_CONDITIONS",
    M="MATHEMATICALLY_ESTABLISHED_UNDER_ASSUMPTIONS",
    D="DEFINITION_DEPENDENT",
    P="PARTIALLY_SUPPORTED",
)
exp = {r["id"]: r for r in read("EXPERIMENT_REGISTRY")}
matrix = []
links = []
findings = []
tab = "|فرضیه|حکم|آزمایش|شاهد و قید|\n|---|---|---|---|\n"
for h, line in zip(read("HYPOTHESIS_REGISTRY"), lines("assessments"), strict=True):
    s, e, q, f, l, m = line.split("|")
    r = exp["EXP-" + e]
    v = r["metric"] + " = " + r["value"]
    a = json.loads(Path("data/raw/" + e[:2] + ".json").read_text())[int(e[-3:]) - 1]
    if e == "02-001":
        v += f", direct p RMS = {a['data']['sweep'][-5]['direct']}"
    if e == "07-011":
        v += ", local conditional = 1"
    if e == "03-011":
        v += ", streams identical = " + str(a["data"]["first"] == a["data"]["second"])
    matrix.append(
        dict(
            **h,
            experiment=r["id"],
            finding=f,
            limitations=l,
            math=m,
            measurement=v,
            assessment=status[s],
            questions=q,
        )
    )
    findings.append(dict(id=h["id"].replace("H", "F"), claim=f, scope=l))
    for j in q.split():
        links.append(
            dict(
                question="RQ" + j,
                hypothesis=h["id"],
                experiment=r["id"],
                measurement=v,
                finding=findings[-1]["id"],
                conclusion=status[s],
            )
        )
    tab += f"|{h['id']}|{dict(C='رد', S='مشروط', M='استنتاج', D='تعریفی', P='جزئی')[s]}|{e}|{f} {l}|\n"
write("HYPOTHESIS_EVALUATION_MATRIX", matrix)
write("EVIDENCE_MATRIX", links)
write("FINDINGS_REGISTRY", findings)
qa = ""
for r, a in zip(read("RESEARCH_QUESTIONS"), lines("answers"), strict=True):
    refs = sorted(set(x["experiment"] for x in links if x["question"] == r["id"]))
    assert refs
    qa += f"**{r['id']}** {a} " + " ".join("`" + v + "`" for v in refs) + "\n\n"
dest = Path("reports/final")
(dest / "RESEARCH_QUESTION_ANSWERS.md").write_text(qa)
(dest / "SCIENTIFIC_FINDINGS.md").write_text(tab)
(dest / "CONTRADICTORY_EVIDENCE.md").write_text(
    "\n\n".join(r["id"] + " " + r["limitations"] for r in matrix)
)
links_table = "|پرسش|فرضیه|آزمایش|یافته|\n|---|---|---|---|\n" + "".join(
    "|"
    + "|".join(l[k] for k in ("question", "hypothesis", "experiment", "finding"))
    + "|\n"
    for l in links
)
text = (dest / "chapters.md").read_text()
for key, v in dict(
    limits=(dest / "LIMITATIONS.md").read_text(),
    answers=qa,
    future=(dest / "FUTURE_RESEARCH.md").read_text(),
    table=tab,
    links=links_table,
).items():
    text = text.replace("{{" + key + "}}", v)
(dest / "FINAL_RESEARCH_REPORT.md").write_text(text)
