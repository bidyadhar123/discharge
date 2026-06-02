import os
import json
from src.ingestion import DocumentIngestionEngine
from src.state import ClinicalAgentState
from src.agent import DischargeSummaryCoreAgent
from src.optimization import SimulatedClinicianReviewer, ReinforcementLearningContextEngine


def main() -> None:
    print("====================================================================")
    print("      INITIALIZING CLINICAL DISCHARGE AI AGENT FRAMEWORK            ")
    print("====================================================================\n")

    source_path = "data/patient_2/patient_2.txt"
    ingestion = DocumentIngestionEngine(source_path)
    raw_content = ingestion.load_raw_content()
    sections = ingestion.segment_sections(raw_content)

    learning_engine = ReinforcementLearningContextEngine()
    agent = DischargeSummaryCoreAgent()

    print("--- RUNNING PASS 1: Baseline Generation ---")
    state_pass_1 = ClinicalAgentState(raw_text=raw_content, partitioned_sections=sections)
    pass_1_output = agent.run_planning_cycle(state_pass_1)

    score_1, critique_1 = SimulatedClinicianReviewer.calculate_alignment_score(pass_1_output["summary_draft"])
    print(f"\n>>> [PASS 1 RESULTS] Reward Alignment Score: {score_1 * 100}%")
    print(f">>> Doctor Feedback: {critique_1}\n")

    learning_engine.ingest_doctor_critique(critique_1)

    print("----------------------------------------------------------------------")
    print("--- RUNNING PASS 2: Contextually Augmented Generation ---")
    print("----------------------------------------------------------------------")
    state_pass_2 = ClinicalAgentState(raw_text=raw_content, partitioned_sections=sections)
    pass_2_output = agent.run_planning_cycle(state_pass_2, learning_feedback_memory=learning_engine.context_memory_register)

    score_2, critique_2 = SimulatedClinicianReviewer.calculate_alignment_score(pass_2_output["summary_draft"])
    print(f"\n>>> [PASS 2 RESULTS] Reward Alignment Score: {score_2 * 100}%")
    print(f">>> Validation Status: {critique_2}\n")

    os.makedirs("output", exist_ok=True)
    with open("output/summary_draft.json", "w", encoding="utf-8") as f:
        json.dump(pass_2_output["summary_draft"], f, indent=4)

    with open("output/execution_trace.json", "w", encoding="utf-8") as f:
        json.dump(pass_2_output["trace_log"], f, indent=4)

    print("====================================================================")
    print(" PROCESS SUCCESSFUL: Final Drafts and Step Traces Saved to /output  ")
    print("====================================================================")


if __name__ == "__main__":
    main()
