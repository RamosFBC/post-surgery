"""
Patient Data Module - Maria Helena Santos Oliveira
Cholecystectomy Case - Complete Medical Journey

This module contains hypothetical patient data in Portuguese for a patient
who underwent laparoscopic cholecystectomy due to symptomatic cholelithiasis.

Files:
- first_encounter.py: Initial ambulatory consultation with diagnosis
- pre_op_consultation.py: Pre-operative evaluation with ASA/risk scores
- hospital_post_op_evaluation.py: Immediate post-op care and surgical report  
- hospital_discharge_evaluation.py: Discharge summary and instructions
- first_post_op_consultation.py: 10-day post-op follow-up with pathology results
"""

from backend.data.first_encounter import (
    PATIENT_INFO,
    CLINICAL_NOTES as FIRST_ENCOUNTER_NOTES,
    EXAM_DATA as FIRST_ENCOUNTER_EXAMS,
    DIAGNOSIS,
    TREATMENT_PLAN,
)

from backend.data.pre_op_consultation import (
    CLINICAL_NOTES as PREOP_NOTES,
    EXAM_DATA as PREOP_EXAMS,
    RISK_ASSESSMENT,
    PREOPERATIVE_ORDERS,
)

from backend.data.hospital_post_op_evaluation import (
    SURGERY_INFO,
    OPERATIVE_REPORT,
    CLINICAL_NOTES as POSTOP_NOTES,
    EXAM_DATA as POSTOP_EXAMS,
    INTRAOPERATIVE_DATA,
)

from backend.data.hospital_discharge_evaluation import (
    DISCHARGE_INFO,
    CLINICAL_NOTES as DISCHARGE_NOTES,
    DISCHARGE_PRESCRIPTIONS,
    DISCHARGE_INSTRUCTIONS,
)

from backend.data.first_post_op_consultation import (
    CLINICAL_NOTES as FOLLOWUP_NOTES,
    EXAM_DATA as FOLLOWUP_EXAMS,
    OUTCOME,
)

# Note: For patient context adapter, import directly:
# from backend.data.patient_adapter import get_maria_helena_context

__all__ = [
    # Patient info
    "PATIENT_INFO",
    # First encounter
    "FIRST_ENCOUNTER_NOTES",
    "FIRST_ENCOUNTER_EXAMS", 
    "DIAGNOSIS",
    "TREATMENT_PLAN",
    # Pre-op
    "PREOP_NOTES",
    "PREOP_EXAMS",
    "RISK_ASSESSMENT",
    "PREOPERATIVE_ORDERS",
    # Surgery
    "SURGERY_INFO",
    "OPERATIVE_REPORT",
    "POSTOP_NOTES",
    "POSTOP_EXAMS",
    "INTRAOPERATIVE_DATA",
    # Discharge
    "DISCHARGE_INFO",
    "DISCHARGE_NOTES",
    "DISCHARGE_PRESCRIPTIONS",
    "DISCHARGE_INSTRUCTIONS",
    # Follow-up
    "FOLLOWUP_NOTES",
    "FOLLOWUP_EXAMS",
    "OUTCOME",
]

