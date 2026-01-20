"""
Alta Hospitalar - Orientações de Alta
Paciente: Maria Helena Santos Oliveira  
Data da Alta: 28/12/2025
"""

from datetime import date, datetime

DISCHARGE_INFO = {
    "paciente": "Maria Helena Santos Oliveira",
    "data_internacao": date(2025, 12, 27),
    "data_alta": date(2025, 12, 28),
    "tempo_internacao": "1 dia",
    "procedimento": "Colecistectomia Videolaparoscópica",
    "medico_assistente": "Dr. Ricardo Mendes - CRM-SP 123456",
}

CLINICAL_NOTES = """
SUMÁRIO DE ALTA HOSPITALAR
Data: 28/12/2025

DIAGNÓSTICO: Colelitíase sintomática (CID-10: K80.2)
PROCEDIMENTO: Colecistectomia Videolaparoscópica em 27/12/2025

EVOLUÇÃO: Pós-operatório imediato estável. Aceitou dieta líquida, progredindo para branda.
Deambulação precoce. Feridas com bom aspecto. Evacuou e urinou. Sem febre.

EXAME FÍSICO NA ALTA:
- BEG, lúcida, orientada, afebril
- PA: 124/76 mmHg | FC: 72 bpm | SpO2: 98% AA
- Abdome: Flácido, levemente doloroso em trocartes, RHA+
- Feridas: Curativos secos, sem sinais flogísticos

CONDIÇÕES: Apta para alta hospitalar.

RETORNO: 06/01/2026 às 14h - Consultório Dr. Ricardo Mendes
"""

EXAM_DATA = {
    "sinais_vitais_alta": {
        "data_hora": datetime(2025, 12, 28, 10, 0),
        "PA": {"sistolica": 124, "diastolica": 76},
        "FC": 72,
        "SpO2": 98,
        "temperatura": 36.4,
        "dor_EVA": 3,
    },
    "avaliacao_feridas": {
        "aspecto": "Bom",
        "sinais_infeccao": False,
        "pontos": "Subdérmicos absorvíveis",
    },
    "funcao_intestinal": {"evacuacao": True, "flatos": True, "aceitacao_dieta": "Boa"},
}

DISCHARGE_PRESCRIPTIONS = {
    "medicacoes": [
        {"medicamento": "Dipirona 500mg", "posologia": "1cp 6/6h se dor", "duracao": "5 dias"},
        {"medicamento": "Paracetamol 750mg", "posologia": "1cp 6/6h (alternar)", "duracao": "5 dias"},
        {"medicamento": "Tramadol 50mg", "posologia": "1cp 8/8h se dor forte", "duracao": "3 dias"},
        {"medicamento": "Omeprazol 20mg", "posologia": "1cp jejum", "duracao": "14 dias"},
    ],
    "medicacoes_retomar": [
        {"medicamento": "Losartana 50mg", "orientacao": "Retomar hoje"},
        {"medicamento": "Metformina 850mg", "orientacao": "Retomar em 48h (30/12)"},
        {"medicamento": "Sinvastatina 20mg", "orientacao": "Continuar normalmente"},
    ],
}

DISCHARGE_INSTRUCTIONS = {
    "cuidados_ferida": [
        "Manter curativos secos 48h, depois lavar com água e sabão",
        "Secar bem, não aplicar pomadas",
        "Pontos absorvíveis - não precisam remoção",
    ],
    "sinais_alerta": [
        "Febre > 38°C",
        "Dor intensa não aliviada",
        "Vermelhidão/secreção nas feridas",
        "Icterícia (olhos/pele amarelados)",
        "Dor na panturrilha ou inchaço em 1 perna",
    ],
    "alimentacao": [
        "Dieta leve e fracionada",
        "Evitar gorduras e frituras por 30 dias",
        "Evitar álcool por 15 dias",
        "Beber 2L água/dia",
    ],
    "atividades": [
        "Repouso relativo 7 dias",
        "Não carregar > 5kg por 15 dias",
        "Não dirigir por 7-10 dias",
        "Exercícios intensos só após liberação médica",
    ],
    "contatos": [
        {"servico": "Consultório", "telefone": "(11) 3045-2000"},
        {"servico": "SAMU", "telefone": "192"},
    ],
}

FOLLOW_UP = {
    "consulta_retorno": {
        "data": date(2026, 1, 6),
        "horario": "14:00",
        "medico": "Dr. Ricardo Mendes",
        "local": "Av. Paulista, 1000, sala 1210",
    },
    "anatomopatologico": {"numero": "AP-2025-45678", "previsao": "7-10 dias úteis"},
}
