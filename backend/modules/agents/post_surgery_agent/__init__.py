"""Post-Surgery Patient Care Agent Module.

This module provides a conversational AI agent specialized in guiding patients
through their post-operative recovery period.

Supports multiple languages:
- English ('en'): Default
- Portuguese ('pt'): Brazilian Portuguese translation  
- Auto-detect ('auto'): Responds in patient's language

Example:
    >>> from backend.modules.agents.post_surgery_agent import create_post_surgery_agent
    
    >>> # Auto-detect language (default)
    >>> agent = create_post_surgery_agent()
    
    >>> # Force Portuguese
    >>> agent = create_post_surgery_agent(language="pt")
"""

from backend.modules.agents.post_surgery_agent.agent import (
    create_post_surgery_agent,
    LANGUAGE_PROMPTS,
)
from backend.modules.agents.post_surgery_agent.prompts import POST_OP_CARE_ASSISTANT_INSTRUCTION_PROMPT
from backend.modules.agents.post_surgery_agent.prompts_pt import POST_OP_CARE_ASSISTANT_INSTRUCTION_PROMPT_PT

__all__ = [
    "create_post_surgery_agent",
    "LANGUAGE_PROMPTS",
    "POST_OP_CARE_ASSISTANT_INSTRUCTION_PROMPT",
    "POST_OP_CARE_ASSISTANT_INSTRUCTION_PROMPT_PT",
]
