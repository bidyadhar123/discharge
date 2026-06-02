import os
import re


class DocumentIngestionEngine:
    """Handles parsing, section segmentation, and cleaning of patient source text files."""

    def __init__(self, file_path: str):
        self.file_path = file_path

    def load_raw_content(self) -> str:
        """Reads the raw textual content from the destination path."""
        if not os.path.exists(self.file_path):
            raise FileNotFoundError(f"Source file not located at: {self.file_path}")
        with open(self.file_path, "r", encoding="utf-8") as f:
            return f.read()

    def segment_sections(self, content: str) -> dict:
        """
        Segments text patterns into high-level logical clinical blocks.
        This provides a fallback index structure for targeted tool lookups.
        """
        sections = {
            "discharge_summary_overview": "",
            "emergency_observation_charts": "",
            "laboratory_reports": "",
            "nursing_documentation": "",
            "imaging_studies": "",
            "drug_charts": ""
        }

        normalized = re.sub(r"\s+", " ", content)

        if "DIAGNOSIS:" in normalized:
            sections["discharge_summary_overview"] = normalized[0:normalized.find("ER OBSERVATION CHART")]
        if "ER OBSERVATION CHART" in normalized:
            start = normalized.find("ER OBSERVATION CHART")
            end = normalized.find("NURSING DOCUMENTATION")
            sections["emergency_observation_charts"] = normalized[start:end] if end != -1 else normalized[start:]
        if "NURSING DOCUMENTATION" in normalized:
            start = normalized.find("NURSING DOCUMENTATION")
            end = normalized.find("CLINICAL PATHOLOGY REPORT")
            sections["nursing_documentation"] = normalized[start:end] if end != -1 else normalized[start:]
        if "CLINICAL PATHOLOGY REPORT" in normalized or "INVESTIGATION" in normalized:
            start = normalized.find("CLINICAL PATHOLOGY REPORT")
            if start == -1:
                start = normalized.find("INVESTIGATION")
            end = normalized.find("USG ABDOMEN")
            sections["laboratory_reports"] = normalized[start:end] if end != -1 else normalized[start:]
        if "USG ABDOMEN" in normalized or "C. T. KUB" in normalized:
            start = normalized.find("USG ABDOMEN")
            if start == -1:
                start = normalized.find("C. T. KUB")
            end = normalized.find("DRUG CHART")
            sections["imaging_studies"] = normalized[start:end] if end != -1 else normalized[start:]
        if "DRUG CHART" in normalized:
            sections["drug_charts"] = normalized[normalized.find("DRUG CHART"):]

        return sections
