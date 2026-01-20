"""Patient Context Module for Agent Initialization.

This module defines the type contracts (DTOs) for patient data that gets injected
into the post-surgery agent at creation time. Following Clean Architecture, these
TypedDicts serve as the "Port" - they define what the agent needs without knowing
where the data comes from.

Design Principles:
    - Patient isolation: Each agent instance is scoped to exactly one patient
    - Type safety: All fields are explicitly typed for IDE/linter support
    - Immutable by convention: Agent receives context at creation, not runtime

Medical Compliance:
    - HIPAA/LGPD: Static context injection prevents cross-patient data access
    - Audit trail: Patient context is deterministic and traceable
"""

from datetime import date
from typing import TypedDict, NotRequired


class PatientInfo(TypedDict):
    """Patient demographics and medical history."""
    
    nome_completo: str
    data_nascimento: date
    idade: int
    sexo: str
    peso_kg: float
    altura_m: float
    imc: float
    telefone: str
    
    # Medical history
    comorbidades: list[str]
    alergias: list[str]
    medicacoes_em_uso: list[str]


class SurgeryInfo(TypedDict):
    """Surgery procedure details."""
    
    procedimento: str
    data_cirurgia: date
    cirurgiao: str
    hospital: str
    duracao_minutos: int
    tipo_anestesia: str
    intercorrencias: NotRequired[str | None]


class DischargeInfo(TypedDict):
    """Hospital discharge summary."""
    
    data_alta: date
    tempo_internacao: str
    condicao_alta: str
    
    # Follow-up
    data_retorno: date
    local_retorno: str


class DischargeInstructions(TypedDict):
    """Post-operative care instructions."""
    
    cuidados_ferida: list[str]
    sinais_alerta: list[str]
    alimentacao: list[str]
    atividades: list[str]
    medicacoes: list[dict]
    contatos: list[dict]


class RiskAssessment(TypedDict):
    """Pre-operative risk evaluation."""
    
    asa_score: str
    asa_descricao: str
    risco_global: str
    recomendacoes_profilaxia: NotRequired[str]


class PatientContext(TypedDict):
    """Complete patient context for agent initialization.
    
    This is the main contract that aggregates all patient data needed by the agent.
    The agent receives this at creation time via dependency injection.
    
    Example:
        >>> context = PatientContext(
        ...     patient_info=patient_info,
        ...     surgery_info=surgery_info,
        ...     discharge_info=discharge_info,
        ...     discharge_instructions=discharge_instructions,
        ...     risk_assessment=risk_assessment,
        ... )
        >>> agent = create_post_surgery_agent(patient_context=context)
    """
    
    patient_info: PatientInfo
    surgery_info: SurgeryInfo
    discharge_info: DischargeInfo
    discharge_instructions: DischargeInstructions
    risk_assessment: RiskAssessment


__all__ = [
    "PatientContext",
    "PatientInfo",
    "SurgeryInfo",
    "DischargeInfo",
    "DischargeInstructions",
    "RiskAssessment",
]
