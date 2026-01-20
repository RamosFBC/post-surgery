"""Post-Surgery Patient Care Agent Module.

This module provides a conversational AI agent specialized in guiding patients
through their post-operative recovery period with patient context injection.

Architecture:
    - Patient Isolation: Each agent instance is scoped to exactly one patient
    - Static Context: Patient data injected at creation, not queried at runtime
    - HIPAA/LGPD Compliant: No cross-patient data access possible

Supports multiple languages:
- English ('en'): Default
- Portuguese ('pt'): Brazilian Portuguese translation  
- Auto-detect ('auto'): Responds in patient's language

Example:
    >>> from backend.modules.agents.post_surgery_agent import create_post_surgery_agent, PatientContext
    >>> from backend.data.patient_adapter import get_maria_helena_context
    
    >>> context = get_maria_helena_context()
    >>> agent, checkpointer, store = create_post_surgery_agent(patient_context=context)
    
    >>> result = agent.invoke(
    ...     {"messages": [{"role": "user", "content": "Olá!"}]},
    ...     {"configurable": {"thread_id": "session_123"}}
    ... )
"""

from backend.modules.agents.post_surgery_agent.agent import (
    create_post_surgery_agent,
    LANGUAGE_PROMPTS,
)
from backend.modules.agents.post_surgery_agent.patient_context import PatientContext
from backend.modules.agents.post_surgery_agent.prompts import POST_OP_CARE_ASSISTANT_INSTRUCTION_PROMPT
from backend.modules.agents.post_surgery_agent.prompts_pt import POST_OP_CARE_ASSISTANT_INSTRUCTION_PROMPT_PT

# Re-export memory components for external configuration
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.store.memory import InMemoryStore

__all__ = [
    # Factory
    "create_post_surgery_agent",
    # Patient Context DTO
    "PatientContext",
    # Prompts
    "LANGUAGE_PROMPTS",
    "POST_OP_CARE_ASSISTANT_INSTRUCTION_PROMPT",
    "POST_OP_CARE_ASSISTANT_INSTRUCTION_PROMPT_PT",
    # Memory components
    "InMemorySaver",
    "InMemoryStore",
]
