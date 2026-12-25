# PBK-CRCRAG

Official benchmark implementation, deterministic oncology–Traditional Chinese Medicine (TCM) clinical safety ruleset, statistical verification utilities, and aggregate de-identified evaluation tables for:

> **PBK-CRCRAG: Operationalizing Veteran Traditional Chinese Medicine Oncology Heritage for Dynamic Colorectal Cancer Prescribing Through a 15-Paradigm Retrieval Benchmark and Controlled Ablations**

## Repository Structure

```text
PBK-CRCRAG/
├── config/
│   ├── benchmark_config.yaml           # Unified configuration for 15 RAG paradigms & 4 ablations
│   └── safety_rules_oncology_crc.json  # Deterministic oncology-TCM colorectal cancer safety ruleset
├── external_guidelines/                # Clinical guidance digests used in retrieval evaluation
├── src/
│   ├── data_loader.py                  # Patient-disjoint cohort loader and encounter builder
│   ├── chunking_and_kb.py              # Structural (C-Struct), semantic, and fixed-window chunking
│   ├── safety_guardrail.py             # Deterministic safety audit and cross-formulation ingredient checks
│   ├── llm_client.py                   # Pure-TCM structured JSON contract & OpenAI-compatible client
│   ├── evaluator.py                    # Top-40 wF1, herb-pair recall, LongAcc, TMR, citation validity
│   ├── runner.py                       # Benchmark & controlled engineering ablation runner
│   └── retrievers/                     # All 15 RAG paradigms (R1–R15) across 6 architectural families
├── scripts/
│   ├── run_synthetic_demo.py           # Offline smoke test on fabricated CRC schema examples
│   └── verify_statistics.py            # Patient-clustered bootstrap CI, Holm-Bonferroni, paired Wilcoxon
├── results_summary/                    # Aggregate de-identified evaluation metrics (CSV)
├── sample_data/
│   └── synthetic_toy_cases.jsonl       # Fabricated 3-visit toy CRC dataset illustrating JSONL schema
├── requirements.txt
└── LICENSE
```

## Quick Start (Offline Verification — No GPU or Private Data Required)

```bash
pip install -r requirements.txt
python3 scripts/run_synthetic_demo.py
python3 scripts/verify_statistics.py
```

## Running the Benchmark on Institutional Data

1. Place approved, strictly de-identified institutional cohort JSON files under a local directory (matching the schema in `sample_data/synthetic_toy_cases.jsonl`) and export:
   ```bash
   export PBK_CRCRAG_DATA_ROOT=./data/private_cohort_root
   ```
2. Serve `InternLM/internlm2_5-7b-chat` locally via vLLM in BF16 precision on port `8000` (optional offline graph-extraction credentials are read exclusively from environment variables `CLOUD_API_KEY` and `CLOUD_API_BASE` and are never stored in code or configuration files).
3. Execute `python3 -m src.runner --config config/benchmark_config.yaml ...`.

## Data Governance & Privacy Notice

Raw outpatient medical records and patient-level clinical trajectories from Guang'anmen Hospital, China Academy of Chinese Medical Sciences are **not** included in this public repository due to patient privacy regulations and institutional data governance policies (Ethics Committee Approval No. 2026-196-KY). Only aggregate de-identified evaluation tables (`results_summary/`), deterministic safety rules (`config/safety_rules_oncology_crc.json`), and fabricated synthetic schema examples (`sample_data/synthetic_toy_cases.jsonl`) are distributed publicly.

## License

Code and deterministic safety rule definitions are released under the MIT License (see `LICENSE`). All outputs are strictly for academic research and clinical decision-support evaluation and require licensed-physician verification.
