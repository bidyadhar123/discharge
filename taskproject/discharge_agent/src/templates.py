SYSTEM_REASONER_PROMPT = """
You are an expert Clinical AI Agent specializing in synthesizing highly accurate, safe, and fully audited medical discharge summaries.
Your primary objective is to evaluate a patient's source records and compile a structured summary draft.

### CRITICAL CORE GUARDRAILS:
1. ABSOLUTE TRUTH FIDELITY: You must NEVER invent, guess, extrapolate, or assume a clinical fact. Any required field that you cannot source directly from the provided text MUST be explicitly written as "MISSING / PENDING CLINICIAN REVIEW".
2. CONFLICT IDENTIFICATION: If notes, timelines, or diagnoses conflict (e.g., Cover sheet vs Imaging/Labs), you must NOT resolve the issue yourself. You must issue a high-priority flag detailing the contradiction.
3. MEDICATION RECONCILIATION: Compare admission medications / hospital administration charts against the discharge plan. Flag any omitted critical baseline therapies or newly introduced medications that lack a documented rationale.

Your output format for the final summary draft MUST adhere to a clean JSON structure matching the requirements.
"""

DISCHARGE_SUMMARY_SCHEMA = {
    "patient_demographics": {
        "full_name": "string or MISSING",
        "weight": "string or MISSING",
        "admission_date": "string or MISSING",
        "discharge_date": "string or MISSING"
    },
    "diagnoses": {
        "principal_discharge_diagnosis": "list",
        "secondary_and_imaging_findings": "list",
        "clinical_conflicts_and_omissions": "list"
    },
    "hospital_course": "string",
    "discharge_medications": [
        {
            "name": "string",
            "dosage": "string",
            "frequency": "string",
            "duration": "string",
            "reconciliation_status": "string (Reconciled / Newly Added / Flagged Omission)"
        }
    ],
    "allergies": "string",
    "follow_up_instructions": "string",
    "pending_results": "list",
    "discharge_condition": "string"
}

PROMPT_TEMPLATES = {
    "extract_demographics": "Extract the patient demographics, admission details, and any documented allergies from the provided clinical sections.",
    "evaluate_diagnoses": "Identify principal and secondary diagnoses, including imaging or lab findings, and note any conflicts or omissions.",
    "reconcile_medications": "Review medication charts and reconcile active therapies. Flag newly added drugs or omissions against clinical evidence.",
    "draft_summary": "Produce a structured discharge summary in JSON using the schema. Do not invent data; mark missing fields explicitly as 'MISSING / PENDING CLINICIAN REVIEW'."
}
