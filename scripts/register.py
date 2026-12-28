from pathlib import Path
import csv


def save(name, fields, rows):
    with open("research/" + name + ".csv", "w") as f:
        w = csv.writer(f)
        w.writerow(fields.split())
        w.writerows(rows)


def lines(name):
    return Path("research/" + name + ".txt").read_text().splitlines()


q = [[f"RQ{i:02}", x] for i, x in enumerate(lines("questions"), 1)]
save("RESEARCH_QUESTIONS", "id question", q)
h = [
    [
        f"H{i:02}",
        *x.split("|"),
        "philosophical/definitional" if i in (5, 15) else "mathematical/computational",
    ]
    for i, x in enumerate(lines("h"), 1)
]
save("HYPOTHESIS_REGISTRY", "id statement variables alternative falsifier class", h)
for name, rows in [("HYPOTHESES", h), ("RESEARCH_QUESTIONS", q)]:
    Path("docs/research_protocol/" + name + ".md").write_text(
        "\n\n".join(" **".join([r[0], r[1] + "**"]) for r in rows)
    )
s = []
bib = ""
for i, line in enumerate(lines("sources"), 1):
    a, t, y, j, d, c = line.split("|")
    s.append(
        [
            f"S{i}",
            a,
            t,
            y,
            j,
            d,
            "https://doi.org/" + d,
            c,
            "article",
            "unverified",
            "unverified",
        ]
    )
    bib += f"@article{{S{i}, author={{{a}}}, title={{{t}}}, year={{{y}}}, journal={{{j}}}, doi={{{d}}}}}\n"
save(
    "SOURCE_REGISTRY",
    "id authors title year journal DOI URL claim type review access",
    s,
)
Path("references/bibliography/REFERENCES.bib").write_text(bib)
