"""
Consulta Pré-Operatória - Avaliação de Risco Cirúrgico
Paciente: Maria Helena Santos Oliveira
Data: 22/12/2025
"""

from datetime import date, datetime

CONSULTATION_INFO = {
    "tipo": "Consulta Pré-Operatória",
    "data": date(2025, 12, 22),
    "paciente": "Maria Helena Santos Oliveira",
    "procedimento_proposto": "Colecistectomia Videolaparoscópica",
    "cirurgiao": "Dr. Ricardo Mendes - CRM-SP 123456",
    "anestesista_avaliador": "Dra. Patrícia Yamamoto - CRM-SP 789012",
}

CLINICAL_NOTES = """
AVALIAÇÃO PRÉ-OPERATÓRIA
Data: 22/12/2025
Anestesista: Dra. Patrícia Yamamoto - CRM-SP 789012

IDENTIFICAÇÃO:
Maria Helena Santos Oliveira, 57 anos, feminino, 78kg, 1,62m

PROCEDIMENTO PROPOSTO:
Colecistectomia Videolaparoscópica Eletiva

HISTÓRIA CLÍNICA RELEVANTE:
- Colelitíase sintomática com cólicas biliares de repetição (diagnóstico confirmado por USG)
- Hipertensão arterial sistêmica há 10 anos - controlada com Losartana 50mg
- Diabetes mellitus tipo 2 há 5 anos - em uso de Metformina 850mg 2x/dia
- Dislipidemia - em uso de Sinvastatina 20mg
- Nega cirurgias abdominais prévias
- Nega alergias medicamentosas
- Nega história de eventos tromboembólicos

AVALIAÇÃO DE VIA AÉREA:
- Mallampati: Classe II
- Abertura bucal: > 3 dedos
- Distância tireomentoniana: > 6 cm
- Mobilidade cervical: Normal
- Dentição: Prótese dentária superior parcial removível
- Previsão de via aérea: Sem dificuldade prevista

AVALIAÇÃO CARDIOVASCULAR:
- PA em consultório: 132/82 mmHg
- FC: 74 bpm, ritmo regular
- Ausculta cardíaca: BRNF em 2T, sem sopros
- Sem história de cardiopatia, IAM, ICC, arritmias
- Capacidade funcional: > 4 METs (consegue subir um lance de escadas sem dispneia)
- Risco cardíaco para cirurgia não-cardíaca: BAIXO (< 1%)

AVALIAÇÃO PULMONAR:
- Ausculta pulmonar: MV presente bilateralmente, sem RA
- Não tabagista
- Sem história de DPOC, asma ou outras pneumopatias
- SpO2 em ar ambiente: 97%
- Risco pulmonar: BAIXO

CLASSIFICAÇÃO ASA (American Society of Anesthesiologists):
ASA II - Paciente com doença sistêmica leve (HAS e DM2 controlados)

ESCORES DE RISCO:

1. ÍNDICE DE RISCO CARDÍACO REVISADO (RCRI - Lee):
   - Cirurgia de alto risco: NÃO (0 pontos)
   - História de cardiopatia isquêmica: NÃO (0 pontos)
   - História de ICC: NÃO (0 pontos)
   - História de AVC/AIT: NÃO (0 pontos)
   - Diabetes insulino-dependente: NÃO (0 pontos)
   - Creatinina > 2.0: NÃO (0 pontos)
   TOTAL: 0 pontos - CLASSE I (Risco de evento cardíaco: 0.4%)

2. CAPRINI SCORE (Risco de TEV):
   - Idade 41-60: 1 ponto
   - Cirurgia laparoscópica > 45min: 2 pontos
   - IMC > 25: 1 ponto
   - História familiar de TEV: 0 pontos
   TOTAL: 4 pontos - RISCO MODERADO
   Recomendação: Profilaxia mecânica + farmacológica

3. SURGICAL APGAR SCORE: Será calculado intraoperatório

EXAMES PRÉ-OPERATÓRIOS:
- Ver seção EXAM_DATA

CONCLUSÃO DA AVALIAÇÃO:
Paciente APTA para procedimento cirúrgico proposto sob anestesia geral.
Risco cirúrgico-anestésico: BAIXO A MODERADO

ORIENTAÇÕES PRÉ-OPERATÓRIAS FORNECIDAS:
1. Jejum absoluto de 8 horas antes da cirurgia
2. Manter Losartana até a véspera (suspender no dia da cirurgia)
3. Suspender Metformina 48 horas antes da cirurgia
4. Manter Sinvastatina
5. Banho com clorexidina degermante na véspera e manhã da cirurgia
6. Trazer exames, carteirinha do convênio e documentos
7. Comparecer ao hospital às 6h do dia 27/12/2025
8. Prótese dentária: remover antes de entrar no centro cirúrgico

TERMO DE CONSENTIMENTO:
Paciente e familiar (esposo João Carlos Oliveira) receberam explicações sobre:
- O procedimento cirúrgico e técnica videolaparoscópica
- Possibilidade de conversão para cirurgia aberta
- Riscos anestésicos e cirúrgicos
- Complicações possíveis (sangramento, infecção, lesão de via biliar, etc.)
- Recuperação pós-operatória esperada

Termo de Consentimento Livre e Esclarecido assinado pela paciente.

Dra. Patrícia Yamamoto - CRM-SP 789012
"""

EXAM_DATA = {
    "data_coleta": datetime(2025, 12, 20, 8, 0),
    "laboratorio": {
        "hemograma": {
            "hemoglobina": {"valor": 13.4, "unidade": "g/dL", "referencia": "12.0-16.0", "status": "normal"},
            "hematocrito": {"valor": 40.8, "unidade": "%", "referencia": "36-46", "status": "normal"},
            "leucocitos": {"valor": 7200, "unidade": "/mm³", "referencia": "4000-11000", "status": "normal"},
            "plaquetas": {"valor": 238000, "unidade": "/mm³", "referencia": "150000-400000", "status": "normal"},
        },
        "funcao_hepatica": {
            "TGO_AST": {"valor": 26, "unidade": "U/L", "referencia": "< 35", "status": "normal"},
            "TGP_ALT": {"valor": 30, "unidade": "U/L", "referencia": "< 35", "status": "normal"},
            "fosfatase_alcalina": {"valor": 88, "unidade": "U/L", "referencia": "35-105", "status": "normal"},
            "GGT": {"valor": 42, "unidade": "U/L", "referencia": "< 40", "status": "levemente elevado"},
            "bilirrubina_total": {"valor": 0.8, "unidade": "mg/dL", "referencia": "< 1.2", "status": "normal"},
            "bilirrubina_direta": {"valor": 0.2, "unidade": "mg/dL", "referencia": "< 0.4", "status": "normal"},
        },
        "funcao_renal": {
            "ureia": {"valor": 30, "unidade": "mg/dL", "referencia": "15-45", "status": "normal"},
            "creatinina": {"valor": 0.85, "unidade": "mg/dL", "referencia": "0.6-1.2", "status": "normal"},
            "TFG_estimada": {"valor": 78, "unidade": "mL/min/1.73m²", "referencia": "> 60", "status": "normal"},
        },
        "glicemia": {
            "glicemia_jejum": {"valor": 112, "unidade": "mg/dL", "referencia": "< 100", "status": "elevado"},
        },
        "coagulacao": {
            "TAP": {"valor": 12.2, "unidade": "segundos", "INR": 1.0, "referencia": "< 1.2", "status": "normal"},
            "TTPA": {"valor": 27, "unidade": "segundos", "referencia": "25-35", "status": "normal"},
        },
        "eletrolitos": {
            "sodio": {"valor": 140, "unidade": "mEq/L", "referencia": "135-145", "status": "normal"},
            "potassio": {"valor": 4.2, "unidade": "mEq/L", "referencia": "3.5-5.0", "status": "normal"},
        },
        "tipagem": {
            "tipo_sanguineo": "A",
            "fator_rh": "Positivo",
        },
    },
    "imagem": {
        "radiografia_torax": {
            "data_realizacao": datetime(2025, 12, 20, 9, 30),
            "laudo": """
RADIOGRAFIA DE TÓRAX (PA e Perfil)

Campos pulmonares expandidos e transparentes.
Seios costofrênicos livres bilateralmente.
Área cardíaca dentro dos limites da normalidade.
Estruturas ósseas e partes moles sem alterações.
Traqueia centrada.

CONCLUSÃO: Radiografia de tórax sem alterações significativas.
            """,
            "conclusao": "Normal",
        },
        "eletrocardiograma": {
            "data_realizacao": datetime(2025, 12, 20, 10, 0),
            "laudo": """
ELETROCARDIOGRAMA DE REPOUSO

Ritmo: Sinusal
Frequência cardíaca: 72 bpm
Eixo elétrico: Normal (entre 0 e +90°)
Onda P: Normal
Intervalo PR: 0,16s (normal)
Complexo QRS: 0,08s (normal)
Intervalo QT/QTc: 0,40s / 0,42s (normal)
Segmento ST: Isoelétrico em todas as derivações
Onda T: Positivas onde esperado

CONCLUSÃO: Ritmo sinusal, sem alterações sugestivas de isquemia ou sobrecarga.
ECG dentro da normalidade.
            """,
            "conclusao": "Normal",
            "ritmo": "Sinusal",
            "fc": 72,
            "alteracoes": None,
        },
    },
}

RISK_ASSESSMENT = {
    "asa_score": {
        "classificacao": "II",
        "descricao": "Paciente com doença sistêmica leve",
        "justificativa": "HAS e DM2 controlados com medicação oral",
    },
    "rcri_score": {
        "pontuacao": 0,
        "classe": "I",
        "risco_evento_cardiaco": "0.4%",
    },
    "caprini_score": {
        "pontuacao": 4,
        "risco": "Moderado",
        "recomendacao_profilaxia": "Mecânica + Farmacológica (Enoxaparina 40mg SC 1x/dia)",
    },
    "risco_global": "Baixo a Moderado",
    "apta_cirurgia": True,
}

PREOPERATIVE_ORDERS = {
    "jejum": "8 horas de jejum absoluto",
    "medicacoes_suspender": [
        {"medicacao": "Metformina 850mg", "orientacao": "Suspender 48h antes"},
        {"medicacao": "Losartana 50mg", "orientacao": "Suspender no dia da cirurgia"},
    ],
    "medicacoes_manter": [
        {"medicacao": "Sinvastatina 20mg", "orientacao": "Manter até a véspera"},
    ],
    "preparo_pele": "Banho com clorexidina degermante na véspera e manhã da cirurgia",
    "tricotomia": "Realizar no centro cirúrgico se necessário",
    "profilaxia_tev": {
        "mecanica": "Meias de compressão elástica",
        "farmacologica": "Enoxaparina 40mg SC - iniciar 12h pós-operatório",
    },
    "antibioticoprofilaxia": "Cefazolina 2g IV na indução anestésica",
    "data_internacao": datetime(2025, 12, 27, 6, 0),
    "data_cirurgia_prevista": date(2025, 12, 27),
}
