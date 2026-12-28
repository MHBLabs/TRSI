# Reproduction
Use Linux, Python 3.12, Git supporting SHA-256, Chromium or google-chrome, Pandoc, poppler-utils and DejaVu Sans. Example from the repository root on Debian with system tools installed

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
export PYTHONPATH=src
python -m pytest -q
bash scripts/reproduce.sh STANDARD
python scripts/check_reports.py
python -m fsr_trsi.lab
```

Open the loopback server on port 8765. No public deployment. The signal page uses archived grids. Dynamics and particle pages issue local Python requests. Other pages explore recorded cases, project records and compare state fields. Larger particle ensembles display error curves. The snapshot widget is a separate deterministic teaching example.

Use QUICK for development, EXTENDED for larger grids and repetitions. Finite enumerations do not need larger grids. Other modes write build/MODE. To vary a case copy configs/05.json and run python scripts/run.py 5 --config COPY. Change parameter values only. STANDARD refuses different raw bytes. Preserve the archive before intentional changes. Different platforms may change floating point serialization. Use a config copy for cross-platform comparisons. Manifests keep first timings.

To regenerate reports after verifying narrative against data run python scripts/register.py, python scripts/synthesis.py, then for n in {0..9} run python scripts/report.py "$n". Use python scripts/render.py reports/final/FINAL_RESEARCH_REPORT.md. Report prose is curated for the archived STANDARD run. Review before changing parameters. HTML embeds figures. PDF pagination can vary.

python scripts/database.py rebuilds build/research.sqlite and build/export.sql. python scripts/database.py build/export.sql imports a trusted local export. Never import untrusted SQL. A–E use data/physical templates and scripts/physical.py. See docs/PHYSICAL_EXPERIMENT_PROTOCOLS.md.
