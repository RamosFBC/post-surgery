"""Patient Data Adapter Module.

This module transforms raw data dictionaries from the patient data files into
the clean PatientContext type expected by the agent. Following Clean Architecture,
this is the "Adapter" that knows about the specific data format and converts it
to the Port interface.

Usage:
    >>> from backend.data.patient_adapter import get_maria_helena_context
    >>> from backend.modules.agents.post_surgery_agent import create_post_surgery_agent
    >>> 
    >>> context = get_maria_helena_context()
    >>> agent, checkpointer, store = create_post_surgery_agent(patient_context=context)
"""

from datetime import date

from backend.data.first_encounter import PATIENT_INFO, CLINICAL_NOTES as FIRST_ENCOUNTER_NOTES
from backend.data.pre_op_consultation import RISK_ASSESSMENT
from backend.data.hospital_post_op_evaluation import SURGERY_INFO, INTRAOPERATIVE_DATA
from backend.data.hospital_discharge_evaluation import (
    DISCHARGE_INFO as RAW_DISCHARGE_INFO,
    DISCHARGE_INSTRUCTIONS as RAW_DISCHARGE_INSTRUCTIONS,
    DISCHARGE_PRESCRIPTIONS,
    FOLLOW_UP,
)

from backend.modules.agents.post_surgery_agent.patient_context import (
    PatientContext,
    PatientInfo,
    SurgeryInfo,
    DischargeInfo,
    DischargeInstructions,
    RiskAssessment,
)


def _extract_medications_from_notes() -> list[str]:
    """Extract current medications from clinical notes.
    
    In a real system, this would query a structured database.
    Here we manually map from the known data.
    """
    return [
        "Losartana 50mg 1x/dia",
        "Metformina 850mg 2x/dia",
        "Sinvastatina 20mg 1x/dia (noite)",
    ]


def _extract_comorbidities() -> list[str]:
    """Extract patient comorbidities from medical history."""
    return [
        "Hipertensão arterial sistêmica (10 anos)",
        "Diabetes mellitus tipo 2 (5 anos)",
        "Dislipidemia",
    ]


def get_maria_helena_context() -> PatientContext:
    """Build PatientContext for Maria Helena Santos Oliveira.
    
    This adapter function transforms the raw data dictionaries into the clean
    PatientContext type required by the agent. Each agent instance receives
    this context at creation time, ensuring patient data isolation.
    
    Returns:
        PatientContext with all patient data for the post-surgery agent.
    
    Example:
        >>> context = get_maria_helena_context()
        >>> print(context["patient_info"]["nome_completo"])
        'Maria Helena Santos Oliveira'
    """
    patient_info = PatientInfo(
        nome_completo=PATIENT_INFO["nome_completo"],
        data_nascimento=PATIENT_INFO["data_nascimento"],
        idade=PATIENT_INFO["idade"],
        sexo=PATIENT_INFO["sexo"],
        peso_kg=78.0,  # From clinical notes
        altura_m=1.62,  # From clinical notes
        imc=29.7,  # Calculated: 78 / (1.62^2)
        telefone=PATIENT_INFO["telefone"],
        comorbidades=_extract_comorbidities(),
        alergias=[],  # "Nega alergias medicamentosas conhecidas"
        medicacoes_em_uso=_extract_medications_from_notes(),
    )
    
    surgery_info = SurgeryInfo(
        procedimento=SURGERY_INFO["procedimento_realizado"],
        data_cirurgia=SURGERY_INFO["data_cirurgia"],
        cirurgiao=SURGERY_INFO["cirurgiao"],
        hospital=SURGERY_INFO["hospital"],
        duracao_minutos=INTRAOPERATIVE_DATA["duracao_cirurgia_min"],
        tipo_anestesia="Geral balanceada (Propofol + Fentanil + Sevoflurano)",
        intercorrencias=INTRAOPERATIVE_DATA["intercorrencias"],
    )
    
    discharge_info = DischargeInfo(
        data_alta=RAW_DISCHARGE_INFO["data_alta"],
        tempo_internacao=RAW_DISCHARGE_INFO["tempo_internacao"],
        condicao_alta="Apta para alta hospitalar - bom estado geral",
        data_retorno=FOLLOW_UP["consulta_retorno"]["data"],
        local_retorno=FOLLOW_UP["consulta_retorno"]["local"],
    )
    
    # Combine prescriptions: new medications + medications to resume
    all_medications = DISCHARGE_PRESCRIPTIONS["medicacoes"] + [
        {"medicamento": med["medicamento"], "posologia": med["orientacao"]}
        for med in DISCHARGE_PRESCRIPTIONS["medicacoes_retomar"]
    ]
    
    discharge_instructions = DischargeInstructions(
        cuidados_ferida=RAW_DISCHARGE_INSTRUCTIONS["cuidados_ferida"],
        sinais_alerta=RAW_DISCHARGE_INSTRUCTIONS["sinais_alerta"],
        alimentacao=RAW_DISCHARGE_INSTRUCTIONS["alimentacao"],
        atividades=RAW_DISCHARGE_INSTRUCTIONS["atividades"],
        medicacoes=all_medications,
        contatos=RAW_DISCHARGE_INSTRUCTIONS["contatos"],
    )
    
    risk_assessment = RiskAssessment(
        asa_score=RISK_ASSESSMENT["asa_score"]["classificacao"],
        asa_descricao=RISK_ASSESSMENT["asa_score"]["descricao"],
        risco_global=RISK_ASSESSMENT["risco_global"],
        recomendacoes_profilaxia=RISK_ASSESSMENT["caprini_score"]["recomendacao_profilaxia"],
    )
    
    return PatientContext(
        patient_info=patient_info,
        surgery_info=surgery_info,
        discharge_info=discharge_info,
        discharge_instructions=discharge_instructions,
        risk_assessment=risk_assessment,
    )


__all__ = ["get_maria_helena_context"]
