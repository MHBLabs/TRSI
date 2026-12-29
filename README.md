# FSR-TRSI

Time, Reversibility and State Identity

**Current interpretation** · [Parent question, hypothesis history and reproducible follow-up](research/LINEAGE.md) · [Question-by-question evidence audit](research/QUESTION_AUDIT.csv) · [FSR](https://mhblabs.github.io/FSR/#trsi)
The reports and original matrix below preserve the v1 checkpoint. Use the audit to assess the scope of each answer.

## Fundamental Structures of Reality

[گزارش نهایی](reports/final/FINAL_RESEARCH_REPORT.pdf) · [خلاصه](reports/final/EXECUTIVE_SUMMARY.md) · [Paper draft](reports/final/SCIENTIFIC_PAPER_DRAFT.md) · [Evidence](research/EVIDENCE_MATRIX.csv)

The same observable can hide distinct trajectories. Reversing momentum can retrace position without restoring signed momentum. Complete restoration removes the observer's distinguishing records under identical laws. These are model results. Five physical protocols await measurements and the literature leads remain unverified.

See [installation and reproduction](REPRODUCIBILITY.md), [definitions](docs/mathematical_framework/DEFINITIONS.md), [protocol digest](docs/research_protocol/RESEARCH_PROTOCOL.md), [data dictionary](DATA_DICTIONARY.md) and [status](PROJECT_STATUS.md).

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
export PYTHONPATH=src
bash scripts/reproduce.sh STANDARD
python -m fsr_trsi.lab
```

The local laboratory uses port 8765. Install Chromium, DejaVu, Pandoc and Poppler for browser and document tests.

## Reports
- [Phase 00](reports/phase_00/PHASE_00_REPORT.md)
- [Phase 01](reports/phase_01/PHASE_01_REPORT.md)
- [Phase 02](reports/phase_02/PHASE_02_REPORT.md)
- [Phase 03](reports/phase_03/PHASE_03_REPORT.md)
- [Phase 04](reports/phase_04/PHASE_04_REPORT.md)
- [Phase 05](reports/phase_05/PHASE_05_REPORT.md)
- [Phase 06](reports/phase_06/PHASE_06_REPORT.md)
- [Phase 07](reports/phase_07/PHASE_07_REPORT.md)
- [Phase 08](reports/phase_08/PHASE_08_REPORT.md)
- [Phase 09](reports/phase_09/PHASE_09_REPORT.md)
