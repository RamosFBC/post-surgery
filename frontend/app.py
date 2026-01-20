import streamlit as st
import os
import sys
from dotenv import load_dotenv

# Load env vars immediately for Langfuse and other configs
load_dotenv()

# Add project root to path so we can import backend modules
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from langgraph.checkpoint.memory import InMemorySaver
from langfuse.langchain import CallbackHandler
from backend.data.patient_adapter import get_maria_helena_context
from backend.modules.agents.post_surgery_agent import create_post_surgery_agent

# Initialize Langfuse Callback Handler
# Ensure LANGFUSE_PUBLIC_KEY, LANGFUSE_SECRET_KEY, LANGFUSE_HOST are in env
langfuse_handler = CallbackHandler()

# UI Translations
UI_BIBLE = {
    "pt": {
        "page_title": "Assistente Pós-Cirúrgico",
        "sidebar_title": "🏥 Contexto do Paciente",
        "sidebar_caption": "Visão do Paciente (Contexto Estático)",
        "patient_info": "👤 Informações do Paciente",
        "name": "Nome",
        "age": "Idade",
        "sex": "Sexo",
        "conditions_meds": "Condições & Medicamentos",
        "chronic_conditions": "Condições Crônicas",
        "current_meds": "Medicamentos em Uso",
        "surgery": "🔪 Cirurgia",
        "procedure": "Procedimento",
        "date": "Data",
        "surgeon": "Cirurgião",
        "discharge": "🏠 Alta Hospitalar",
        "condition": "Condição",
        "follow_up": "Retorno",
        "language_label": "Idioma do Agente / Interface",
        "reset_btn": "Reiniciar Conversa",
        "main_title": "👩‍⚕️ Assistente de Cuidados Pós-Operatórios",
        "assisting": "Assistindo paciente",
        "chat_placeholder": "Digite sua dúvida aqui...",
        "thinking": "Pensando...",
        "greeting": "Olá! Sou sua assistente virtual de recuperação pós-cirúrgica. Como você está se sentindo hoje?",
        "error": "Erro"
    },
    "en": {
        "page_title": "Post-Surgery Assistant",
        "sidebar_title": "🏥 Patient Context",
        "sidebar_caption": "Static Context Pattern Demo",
        "patient_info": "👤 Patient Info",
        "name": "Name",
        "age": "Age",
        "sex": "Sex",
        "conditions_meds": "Conditions & Meds",
        "chronic_conditions": "Chronic Conditions",
        "current_meds": "Current Meds",
        "surgery": "🔪 Surgery",
        "procedure": "Procedure",
        "date": "Date",
        "surgeon": "Surgeon",
        "discharge": "� Discharge",
        "condition": "Condition",
        "follow_up": "Follow-up",
        "language_label": "Agent Language / Interface",
        "reset_btn": "Reset Conversation",
        "main_title": "👩‍⚕️ Post-Operative Care Assistant",
        "assisting": "Assisting patient",
        "chat_placeholder": "Type your question here...",
        "thinking": "Thinking...",
        "greeting": "Hello! I am your virtual post-surgery recovery assistant. How are you feeling today?",
        "error": "Error"
    }
}

# Default to PT
DEFAULT_LANG = "pt"



# Language Selector (moved up to control UI language)
language_options = ["pt", "en", "auto"]
# Default index 0 is 'pt' in this list (since we want default Portuguese)
language = st.sidebar.selectbox("Idioma / Language", language_options, index=0)

# Clean language code for UI dict (auto -> pt default for UI labels)
ui_lang = "pt" if language == "auto" else language
T = UI_BIBLE[ui_lang]

# Determine greeting based on language
greeting = T["greeting"]

# Initialize Session State
if "checkpointer" not in st.session_state:
    st.session_state.checkpointer = InMemorySaver()

if "thread_id" not in st.session_state:
    st.session_state.thread_id = "demo_session_001"

if "messages" not in st.session_state:
    st.session_state.messages = []
    # Initial greeting
    st.session_state.messages.append({"role": "assistant", "content": greeting})

# --- Sidebar: Patient Context ---
st.sidebar.title(T["sidebar_title"])
st.sidebar.caption(T["sidebar_caption"])
st.sidebar.markdown("---")

# Load context freshly
context = get_maria_helena_context()
p_info = context["patient_info"]
s_info = context["surgery_info"]
d_info = context["discharge_info"]

st.sidebar.subheader(T["patient_info"])
st.sidebar.markdown(f"**{T['name']}:** {p_info['nome_completo']}")
st.sidebar.markdown(f"**{T['age']}:** {p_info['idade']} | **{T['sex']}:** {p_info['sexo']}")
with st.sidebar.expander(T["conditions_meds"]):
    st.markdown(f"**{T['chronic_conditions']}:**")
    for c in p_info["comorbidades"]:
        st.markdown(f"- {c}")
    st.markdown(f"**{T['current_meds']}:**")
    for m in p_info["medicacoes_em_uso"]:
        st.markdown(f"- {m}")

st.sidebar.subheader(T["surgery"])
st.sidebar.markdown(f"**{T['procedure']}:** {s_info['procedimento']}")
st.sidebar.markdown(f"**{T['date']}:** {s_info['data_cirurgia']}")
st.sidebar.markdown(f"**{T['surgeon']}:** {s_info['cirurgiao']}")

st.sidebar.subheader(T["discharge"])
st.sidebar.markdown(f"**{T['date']}:** {d_info['data_alta']}")
st.sidebar.markdown(f"**{T['condition']}:** {d_info['condicao_alta']}")
st.sidebar.markdown(f"**{T['follow_up']}:** {d_info['data_retorno']}")

st.sidebar.markdown("---")
# Language selector is at the top now

if st.sidebar.button(T["reset_btn"]):
    st.session_state.messages = []
    st.session_state.messages.append({"role": "assistant", "content": greeting})
    st.session_state.checkpointer = InMemorySaver() # Reset memory
    st.session_state.thread_id = "session_" + os.urandom(4).hex()
    st.rerun()

# --- Main Chat Area ---

st.title(T["main_title"])
st.markdown(f"{T['assisting']}: **{p_info['nome_completo']}**")

# Create Agent with persistent checkpointer
# We recreate the agent object each run to pick up config changes (like language),
# but passing the SAME checkpointer object ensures memory persists.
agent, _, _ = create_post_surgery_agent(
    patient_context=context, 
    language=language, 
    checkpointer=st.session_state.checkpointer
)

# Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User Input
if prompt := st.chat_input(T["chat_placeholder"]):
    # 1. Display User Message
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # 2. Get Agent Response
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        message_placeholder.markdown(T["thinking"])
        
        try:
            config = {
                "configurable": {"thread_id": st.session_state.thread_id},
                "callbacks": [langfuse_handler]
            }
            
            # Invoke agent
            # Note: We only pass the NEW message. LangGraph checkpointer handles history.
            response = agent.invoke(
                {"messages": [{"role": "user", "content": prompt}]}, 
                config
            )
            
            # Get the last message from response
            agent_response = response["messages"][-1].content
            
            message_placeholder.markdown(agent_response)
            st.session_state.messages.append({"role": "assistant", "content": agent_response})
            
        except Exception as e:
            message_placeholder.error(f"Error: {str(e)}")
