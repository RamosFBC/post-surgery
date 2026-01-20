import os
from typing import Literal

from dotenv import load_dotenv
from tavily import TavilyClient
from deepagents import create_deep_agent

from backend.modules.agents.post_surgery_agent.prompts import POST_OP_CARE_ASSISTANT_INSTRUCTION_PROMPT
from backend.modules.agents.post_surgery_agent.prompts_pt import POST_OP_CARE_ASSISTANT_INSTRUCTION_PROMPT_PT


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
):
    """
    Create a post-surgery patient care advisor agent.
    
    Args:
        model: The LLM model to use. Defaults to 'gpt-5-mini'.
        language: Language for the agent's responses.
            - 'en': English (uses English prompt)
            - 'pt': Portuguese (uses fully translated Portuguese prompt)
            - 'auto': Auto-detect and respond in patient's language (default)
    
    Returns:
        A configured deep agent ready to assist post-surgery patients.
    
    Example:
        >>> # Auto-detect language (default)
        >>> agent = create_post_surgery_agent()
        
        >>> # Force Portuguese
        >>> agent = create_post_surgery_agent(language="pt")
        
        >>> result = agent.invoke({
        ...     "messages": [{"role": "user", "content": "Minha incisão está vermelha, é normal?"}]
        ... })
    """
    load_dotenv()
    
    # Select the appropriate system prompt based on language
    if language == "auto":
        # Use English base prompt + auto-detection instruction
        system_prompt = POST_OP_CARE_ASSISTANT_INSTRUCTION_PROMPT + AUTO_DETECT_LANGUAGE_INSTRUCTION
    else:
        # Use the language-specific translated prompt
        system_prompt = LANGUAGE_PROMPTS.get(language, LANGUAGE_PROMPTS["en"])
    
    tavily_client = TavilyClient(api_key=os.environ["TAVILY_API_KEY"])
    internet_search = _create_internet_search_tool(tavily_client)
    
    return create_deep_agent(
        tools=[internet_search],
        system_prompt=system_prompt,
        model=model,
    )


# Export the factory function and prompts for external use
__all__ = [
    "create_post_surgery_agent",
    "POST_OP_CARE_ASSISTANT_INSTRUCTION_PROMPT",
    "POST_OP_CARE_ASSISTANT_INSTRUCTION_PROMPT_PT",
    "LANGUAGE_PROMPTS",
]


if __name__ == "__main__":
    # Example usage: test with Portuguese input (auto-detection)
    agent = create_post_surgery_agent(language="auto")
    result = agent.invoke({
        "messages": [{
            "role": "user",
            "content": "Oi, fiz uma cirurgia de joelho há 2 dias. Minha incisão está um pouco vermelha, isso é normal?"
        }]
    })
    print(result["messages"][-1].content)