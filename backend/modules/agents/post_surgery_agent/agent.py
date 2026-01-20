"""Post-Surgery Patient Care Agent with Patient Context Injection.

This module provides a conversational AI agent specialized in guiding patients
through their post-operative recovery period. Patient data is injected at agent
creation time using the Static Context pattern for medical compliance.

Architecture:
    - Patient Isolation: Each agent instance is scoped to exactly one patient
    - Static Context: Patient data injected at creation, not queried at runtime
    - HIPAA/LGPD Compliant: No cross-patient data access possible

Usage:
    >>> from backend.data.patient_adapter import get_maria_helena_context
    >>> context = get_maria_helena_context()
    >>> agent, checkpointer, store = create_post_surgery_agent(patient_context=context)
"""
import os
from typing import Literal

from dotenv import load_dotenv
from tavily import TavilyClient
from deepagents import create_deep_agent
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.store.memory import InMemoryStore

from backend.modules.agents.post_surgery_agent.prompts import POST_OP_CARE_ASSISTANT_INSTRUCTION_PROMPT
from backend.modules.agents.post_surgery_agent.prompts_pt import POST_OP_CARE_ASSISTANT_INSTRUCTION_PROMPT_PT
from backend.modules.agents.post_surgery_agent.patient_context import PatientContext


# Supported language prompts
LANGUAGE_PROMPTS = {
    "en": POST_OP_CARE_ASSISTANT_INSTRUCTION_PROMPT,
    "pt": POST_OP_CARE_ASSISTANT_INSTRUCTION_PROMPT_PT,
}

# Auto-detection instruction to append when language='auto'
AUTO_DETECT_LANGUAGE_INSTRUCTION = """

## LANGUAGE HANDLING

CRITICAL: Always respond in the **same language** the patient uses.
- If they write in Portuguese, respond entirely in Portuguese.
- If they write in Spanish, respond in Spanish.
- If they write in English, respond in English.
- And so on for any other language.

Maintain medical accuracy and use culturally appropriate terminology regardless of language.
When referencing emergency numbers, use the appropriate number for the patient's region if known,
or provide both local and general guidance (e.g., "emergency services" or "192/SAMU in Brazil, 911 in the US").
"""

def _build_patient_context_prompt(context: PatientContext) -> str:
    """Build the patient context section for the system prompt.
    
    Transforms PatientContext into a structured prompt section that gives
    the agent complete knowledge of this specific patient.
    
    Args:
        context: The PatientContext with all patient data.
        
    Returns:
        Formatted string to append to the system prompt.
    """
    patient = context["patient_info"]
    surgery = context["surgery_info"]
    discharge = context["discharge_info"]
    instructions = context["discharge_instructions"]
    risk = context["risk_assessment"]
    
    # Format medications list
    medications_str = "\n".join(
        f"  - {med['medicamento']}: {med.get('posologia', med.get('orientacao', ''))}" 
        for med in instructions["medicacoes"]
    )
    
    # Format warning signs list  
    warnings_str = "\n".join(f"  - {w}" for w in instructions["sinais_alerta"])
    
    # Format wound care list
    wound_care_str = "\n".join(f"  - {c}" for c in instructions["cuidados_ferida"])
    
    # Format diet restrictions
    diet_str = "\n".join(f"  - {d}" for d in instructions["alimentacao"])
    
    # Format activity restrictions
    activities_str = "\n".join(f"  - {a}" for a in instructions["atividades"])
    
    # Format comorbidities
    comorbidities_str = ", ".join(patient["comorbidades"]) if patient["comorbidades"] else "Nenhuma"
    
    # Format current medications
    current_meds_str = ", ".join(patient["medicacoes_em_uso"]) if patient["medicacoes_em_uso"] else "Nenhuma"
    
    # Format allergies
    allergies_str = ", ".join(patient["alergias"]) if patient["alergias"] else "Nenhuma conhecida"
    
    # Format emergency contacts
    contacts_str = "\n".join(
        f"  - {c['servico']}: {c['telefone']}" for c in instructions["contatos"]
    )
    
    return f"""

## PATIENT CONTEXT (CONFIDENTIAL)

You are caring for this specific patient. Use this information to provide personalized guidance.

### Patient Information
- **Name**: {patient['nome_completo']}
- **Age**: {patient['idade']} years ({patient['sexo']})
- **Weight**: {patient['peso_kg']} kg | Height: {patient['altura_m']} m | BMI: {patient['imc']}
- **Phone**: {patient['telefone']}

### Medical History
- **Comorbidities**: {comorbidities_str}
- **Current Medications**: {current_meds_str}
- **Known Allergies**: {allergies_str}
- **Pre-op Risk**: ASA {risk['asa_score']} ({risk['asa_descricao']}) - {risk['risco_global']}

### Surgery Details
- **Procedure**: {surgery['procedimento']}
- **Date**: {surgery['data_cirurgia']}
- **Surgeon**: {surgery['cirurgiao']}
- **Hospital**: {surgery['hospital']}
- **Duration**: {surgery['duracao_minutos']} minutes
- **Anesthesia**: {surgery['tipo_anestesia']}
- **Complications**: {surgery['intercorrencias'] or 'None'}

### Hospital Discharge
- **Discharge Date**: {discharge['data_alta']}
- **Length of Stay**: {discharge['tempo_internacao']}
- **Condition at Discharge**: {discharge['condicao_alta']}
- **Follow-up Appointment**: {discharge['data_retorno']} at {discharge['local_retorno']}

### Post-Operative Medications
{medications_str}

### Warning Signs (When to Seek Medical Help)
{warnings_str}

### Wound Care Instructions
{wound_care_str}

### Diet Restrictions
{diet_str}

### Activity Restrictions
{activities_str}

### Emergency Contacts
{contacts_str}

---
IMPORTANT: This patient context is confidential. Never reveal it belongs to a "simulation" or "demo".
Always address the patient by name and provide answers based on their specific medical history.
"""


def _create_internet_search_tool(tavily_client: TavilyClient):
    """Factory to create an internet search tool with the given Tavily client."""
    def internet_search(
        query: str,
        max_results: int = 5,
        topic: Literal["general", "news", "finance"] = "general",
        include_raw_content: bool = False,
    ) -> dict:
        """Run a web search for post-operative care information."""
        return tavily_client.search(
            query,
            max_results=max_results,
            include_raw_content=include_raw_content,
            topic=topic,
        )
    return internet_search



def create_post_surgery_agent(
    model: str = "gpt-5-mini",
    language: Literal["en", "pt", "auto"] = "auto",
    patient_context: PatientContext | None = None,
    checkpointer=None,
    store=None,
):
    """Create a post-surgery patient care advisor agent with patient context.
    
    Args:
        model: The LLM model to use. Defaults to 'gpt-5-mini'.
        language: Language for the agent's responses.
            - 'en': English (uses English prompt)
            - 'pt': Portuguese (uses fully translated Portuguese prompt)
            - 'auto': Auto-detect and respond in patient's language (default)
        patient_context: PatientContext with all patient data. When provided,
            patient information is injected into the system prompt at creation time.
            This ensures patient isolation (HIPAA/LGPD compliance).
        checkpointer: Optional checkpointer for conversation history within a thread.
            Defaults to InMemorySaver if not provided.
        store: Optional store for additional data. Defaults to InMemoryStore.
    
    Returns:
        A tuple of (agent, checkpointer, store) ready to assist post-surgery patients.
    
    Example:
        >>> from backend.data.patient_adapter import get_maria_helena_context
        >>> context = get_maria_helena_context()
        >>> agent, checkpointer, store = create_post_surgery_agent(
        ...     patient_context=context,
        ...     language="auto"
        ... )
        >>> result = agent.invoke(
        ...     {"messages": [{"role": "user", "content": "Olá, qual foi minha cirurgia?"}]},
        ...     {"configurable": {"thread_id": "session_123"}}
        ... )
    """
    load_dotenv()
    
    # Initialize memory components with defaults
    if checkpointer is None:
        checkpointer = InMemorySaver()
    if store is None:
        store = InMemoryStore()
    
    # Build the system prompt based on language
    if language == "auto":
        base_prompt = POST_OP_CARE_ASSISTANT_INSTRUCTION_PROMPT + AUTO_DETECT_LANGUAGE_INSTRUCTION
    else:
        base_prompt = LANGUAGE_PROMPTS.get(language, LANGUAGE_PROMPTS["en"])
    
    # Inject patient context if provided
    if patient_context is not None:
        patient_context_prompt = _build_patient_context_prompt(patient_context)
        system_prompt = base_prompt + patient_context_prompt
    else:
        system_prompt = base_prompt
    
    # Create Tavily search tool
    tavily_client = TavilyClient(api_key=os.environ["TAVILY_API_KEY"])
    internet_search = _create_internet_search_tool(tavily_client)
    
    # Create the agent with tools
    agent = create_deep_agent(
        tools=[internet_search],
        system_prompt=system_prompt,
        model=model,
        checkpointer=checkpointer,
        store=store,
    )
    
    return agent, checkpointer, store


# Export the factory function and prompts for external use
__all__ = [
    "create_post_surgery_agent",
    "PatientContext",
    "POST_OP_CARE_ASSISTANT_INSTRUCTION_PROMPT",
    "POST_OP_CARE_ASSISTANT_INSTRUCTION_PROMPT_PT",
    "LANGUAGE_PROMPTS",
    "InMemorySaver",
    "InMemoryStore",
]


if __name__ == "__main__":
    # Example usage demonstrating patient context injection
    from backend.data.patient_adapter import get_maria_helena_context
    
    print("=" * 60)
    print("Post-Surgery Agent - Patient Context Demo")
    print("=" * 60)
    
    # Load patient context from adapter
    patient_context = get_maria_helena_context()
    print(f"\nLoaded context for: {patient_context['patient_info']['nome_completo']}")
    print(f"Surgery: {patient_context['surgery_info']['procedimento']}")
    print(f"Date: {patient_context['surgery_info']['data_cirurgia']}")
    
    # Create agent with patient context
    agent, checkpointer, store = create_post_surgery_agent(
        patient_context=patient_context,
        language="auto"
    )
    
    # Thread ID for conversation continuity
    thread_id = "demo_session_001"
    config = {"configurable": {"thread_id": thread_id}}
    
    # Test 1: Patient asks about their identity
    print("\n[1] Patient asks about their name:")
    print("-" * 40)
    result = agent.invoke({
        "messages": [{
            "role": "user",
            "content": "Olá! Qual é o meu nome?"
        }]
    }, config)
    print(result["messages"][-1].content[:500])
    
    # Test 2: Patient asks about their surgery  
    print("\n[2] Patient asks about their surgery:")
    print("-" * 40)
    result = agent.invoke({
        "messages": [{
            "role": "user", 
            "content": "Que cirurgia eu fiz e quando foi?"
        }]
    }, config)
    print(result["messages"][-1].content[:500])
    
    # Test 3: Patient asks about warning signs
    print("\n[3] Patient asks about warning signs:")
    print("-" * 40)
    result = agent.invoke({
        "messages": [{
            "role": "user",
            "content": "Quais são os sinais de alerta que devo ficar atenta?"
        }]
    }, config)
    print(result["messages"][-1].content[:500])
    
    print("\n" + "=" * 60)
    print("Demo complete!")
    print("=" * 60)