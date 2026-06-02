from typing import List, Dict, Any


class ClinicalAgentState:
    """Manages memory context and dynamically tracks execution tasks for the agent loop."""

    def __init__(self, raw_text: str, partitioned_sections: dict):
        self.raw_source_text = raw_text
        self.sections = partitioned_sections

        self.current_plan: List[str] = [
            "Extract Patient Demographics",
            "Evaluate Diagnostic Mappings",
            "Execute Medication Reconciliation",
            "Synthesize Final Draft Summary"
        ]

        self.extracted_facts: Dict[str, Any] = {
            "demographics": {},
            "diagnoses": {},
            "medications": {},
            "allergies": "Pending Review",
            "follow_up": {}
        }

        self.validation_alerts: List[str] = []
        self.execution_trace: List[Dict[str, Any]] = []
        self.iteration_count = 0
        self.max_iteration_cap = 10

    def record_step_trace(self, reasoning: str, action: str, inputs: dict, result: str, next_step: str):
        """Appends an immutable execution state record for granular audit visibility."""
        self.execution_trace.append({
            "step_index": len(self.execution_trace) + 1,
            "reasoning_rationale": reasoning,
            "action_chosen": action,
            "injected_parameters": inputs,
            "tool_execution_result": result,
            "subsequent_decision": next_step
        })
