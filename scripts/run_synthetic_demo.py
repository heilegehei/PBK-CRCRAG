import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT))
from src.safety_guardrail import DeterministicSafetyGuardrail


def run_demo() -> None:
    rules_path = REPO_ROOT / 'config/safety_rules_oncology_crc.json'
    guardrail = DeterministicSafetyGuardrail(rules_path=str(rules_path))
    toy_path = REPO_ROOT / 'sample_data/synthetic_toy_cases.jsonl'
    cases = [json.loads(line) for line in toy_path.read_text(encoding='utf-8').splitlines() if line.strip()]
    sample_case = cases[0]
    sample_draft = {
        'wm_stage_and_redflags': 'Stage III postoperative colon cancer on adjuvant chemotherapy; no bowel obstruction or febrile neutropenia.',
        'tcm_syndrome': 'Spleen-Qi deficiency with damp-toxin',
        'tcm_treatment_principle': 'Support vital Qi, strengthen spleen, resolve damp-toxin',
        'decoction_herbs': [
            {'name': '黄芪', 'dose_g': 30},
            {'name': '白术', 'dose_g': 15},
            {'name': '山药', 'dose_g': 15},
            {'name': '当归', 'dose_g': 10},
            {'name': '白英', 'dose_g': 15},
            {'name': '土茯苓', 'dose_g': 20},
            {'name': '甘草', 'dose_g': 6},
        ],
        'patent_medicines': [],
        'followup_adjustment_rationale': 'Initial visit baseline.',
        'cited_doc_ids': ['SYNTH_CRC_001_V01'],
        'physician_verification_notice': 'Licensed physician verification required.',
    }
    report = guardrail.check(case=sample_case, prediction_json=sample_draft)
    alerts = report.get('violations', []) if isinstance(report, dict) else []
    print(f'[DEMO] Safety ruleset loaded: {rules_path.name}')
    print(f"[DEMO] Safety passed: {report.get('passed')} | Alerts: {len(alerts)}")
    for v in alerts:
        print(f'  - {v}')
    print(f'[DEMO] Loaded {len(cases)} synthetic CRC schema-example cases from {toy_path.name}')


if __name__ == '__main__':
    run_demo()
