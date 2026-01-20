"""
Primeiro Atendimento - Consulta Ambulatorial
Paciente: Maria Helena Santos Oliveira
Data: 15/12/2025
"""

from datetime import date, datetime

PATIENT_INFO = {
    "nome_completo": "Maria Helena Santos Oliveira",
    "data_nascimento": date(1968, 5, 22),
    "idade": 57,
    "sexo": "Feminino",
    "cpf": "123.456.789-00",
    "estado_civil": "Casada",
    "profissao": "Professora aposentada",
    "telefone": "(11) 98765-4321",
    "endereco": "Rua das Acácias, 245 - São Paulo/SP",
    "convenio": "Unimed",
    "carteirinha": "0012345678",
}

CLINICAL_NOTES = """
CONSULTA AMBULATORIAL - PRIMEIRA AVALIAÇÃO
Data: 15/12/2025
Médico: Dr. Ricardo Mendes - CRM-SP 123456

QUEIXA PRINCIPAL:
"Dor forte na barriga do lado direito que vai para as costas, depois de comer."

HISTÓRIA DA DOENÇA ATUAL:
Paciente relata quadro de dor em hipocôndrio direito há aproximadamente 3 meses, de caráter 
episódico, com piora progressiva nas últimas 4 semanas. Refere que a dor tem início após 
alimentação, principalmente após ingestão de alimentos gordurosos, com irradiação para região 
dorsal direita e escápula. Os episódios duram em média 2-4 horas e são acompanhados de náuseas, 
eventualmente com vômitos. Nega febre, icterícia ou acolia fecal. Relata episódio mais intenso 
há 5 dias, que a levou a procurar pronto-socorro, onde recebeu medicação sintomática e alta 
após melhora clínica.

Escala de dor nos episódios: 8/10
Frequência: 2-3 episódios por semana

HISTÓRIA PATOLÓGICA PREGRESSA:
- Hipertensão arterial sistêmica em tratamento há 10 anos
- Diabetes mellitus tipo 2 diagnosticado há 5 anos, em uso de metformina
- Dislipidemia em tratamento
- Nega cirurgias prévias
- Nega alergias medicamentosas conhecidas

MEDICAÇÕES EM USO:
- Losartana 50mg 1x/dia
- Metformina 850mg 2x/dia
- Sinvastatina 20mg 1x/dia à noite

HISTÓRIA FAMILIAR:
- Mãe: falecida por AVC aos 72 anos, tinha diabetes
- Pai: hipertenso, vivo, 82 anos
- Irmã: colelitíase operada aos 45 anos

HISTÓRIA SOCIAL:
- Não tabagista
- Etilismo social ocasional
- Sedentária

EXAME FÍSICO:
- Estado geral: Bom, lúcida, orientada, corada, hidratada, anictérica, acianótica
- PA: 138/86 mmHg | FC: 78 bpm | FR: 16 irpm | Temperatura: 36,4°C | Peso: 78kg | Altura: 1,62m | IMC: 29,7 kg/m²
- Cabeça e pescoço: Sem alterações
- Aparelho respiratório: Murmúrio vesicular presente bilateralmente, sem ruídos adventícios
- Aparelho cardiovascular: Bulhas rítmicas, normofonéticas, em 2 tempos, sem sopros
- Abdome: Globoso, flácido, ruídos hidroaéreos presentes, doloroso à palpação profunda em 
  hipocôndrio direito, Sinal de Murphy positivo, sem sinais de irritação peritoneal, 
  sem massas palpáveis, fígado não palpável
- Extremidades: Sem edemas, pulsos periféricos presentes e simétricos

HIPÓTESE DIAGNÓSTICA:
1. Colelitíase sintomática (cólica biliar de repetição)
2. Diagnósticos diferenciais a excluir: colecistite aguda, coledocolitíase

CONDUTA:
1. Solicitar exames laboratoriais (hemograma, função hepática, amilase, lipase, glicemia)
2. Solicitar ultrassonografia de abdome superior
3. Orientações dietéticas: evitar alimentos gordurosos e frituras
4. Prescrever antiespasmódico se dor (Buscopan Composto)
5. Retorno em 7 dias com exames para definição terapêutica

Assinatura Digital: Dr. Ricardo Mendes - CRM-SP 123456
"""

EXAM_DATA = {
    "data_coleta": datetime(2025, 12, 15, 14, 30),
    "laboratorio": {
        "hemograma": {
            "hemoglobina": {"valor": 13.2, "unidade": "g/dL", "referencia": "12.0-16.0"},
            "hematocrito": {"valor": 40.1, "unidade": "%", "referencia": "36-46"},
            "leucocitos": {"valor": 7800, "unidade": "/mm³", "referencia": "4000-11000"},
            "plaquetas": {"valor": 245000, "unidade": "/mm³", "referencia": "150000-400000"},
        },
        "funcao_hepatica": {
            "TGO_AST": {"valor": 28, "unidade": "U/L", "referencia": "< 35"},
            "TGP_ALT": {"valor": 32, "unidade": "U/L", "referencia": "< 35"},
            "fosfatase_alcalina": {"valor": 95, "unidade": "U/L", "referencia": "35-105"},
            "GGT": {"valor": 48, "unidade": "U/L", "referencia": "< 40", "status": "levemente elevado"},
            "bilirrubina_total": {"valor": 0.9, "unidade": "mg/dL", "referencia": "< 1.2"},
            "bilirrubina_direta": {"valor": 0.3, "unidade": "mg/dL", "referencia": "< 0.4"},
        },
        "pancreas": {
            "amilase": {"valor": 68, "unidade": "U/L", "referencia": "28-100"},
            "lipase": {"valor": 42, "unidade": "U/L", "referencia": "< 60"},
        },
        "glicemia": {
            "glicemia_jejum": {"valor": 118, "unidade": "mg/dL", "referencia": "< 100", "status": "elevado"},
            "hemoglobina_glicada": {"valor": 7.2, "unidade": "%", "referencia": "< 7.0", "status": "levemente elevado"},
        },
        "funcao_renal": {
            "ureia": {"valor": 32, "unidade": "mg/dL", "referencia": "15-45"},
            "creatinina": {"valor": 0.9, "unidade": "mg/dL", "referencia": "0.6-1.2"},
        },
        "coagulacao": {
            "TAP": {"valor": 12.5, "unidade": "segundos", "INR": 1.0, "referencia": "< 1.2"},
            "TTPA": {"valor": 28, "unidade": "segundos", "referencia": "25-35"},
        },
    },
    "imagem": {
        "ultrassonografia_abdome_superior": {
            "data_realizacao": datetime(2025, 12, 17, 10, 0),
            "local": "Clínica São Lucas - Diagnóstico por Imagem",
            "medico_laudador": "Dra. Fernanda Costa - CRM-SP 654321",
            "laudo": """
ULTRASSONOGRAFIA DE ABDOME SUPERIOR

TÉCNICA: Exame realizado com transdutor convexo multifrequencial.

ACHADOS:
FÍGADO: Dimensões normais, contornos regulares, ecotextura homogênea, sem lesões focais. 
Veias hepáticas e veia porta de calibre normal.

VESÍCULA BILIAR: Normodistendida, paredes espessadas (4mm - limite superior da normalidade), 
contendo MÚLTIPLOS CÁLCULOS no seu interior, o maior medindo aproximadamente 15mm de diâmetro. 
Os cálculos são hiperecogênicos com sombra acústica posterior bem definida. 
Murphy ultrassonográfico POSITIVO.

VIAS BILIARES: Colédoco com calibre normal (4mm). Vias biliares intra-hepáticas não dilatadas.

PÂNCREAS: Visualização parcial, sem alterações evidentes nos segmentos avaliados.

BAÇO: Dimensões e ecotextura normais.

RINS: Forma, dimensões e ecotextura normais bilateralmente. Boa diferenciação córtico-medular.
Ausência de dilatação pielocalicial. Sem evidência de cálculos.

AORTA: Calibre e trajeto normais.

CONCLUSÃO:
1. Colelitíase múltipla (cálculos biliares) - maior cálculo com 15mm
2. Espessamento parietal vesicular leve (possível colecistite crônica)
3. Vias biliares sem dilatação
4. Demais estruturas abdominais superiores sem alterações ultrassonográficas
            """,
            "achados_resumo": {
                "vesicula_biliar": {
                    "status": "alterada",
                    "parede_espessura_mm": 4,
                    "calculos": True,
                    "numero_calculos": "múltiplos",
                    "maior_calculo_mm": 15,
                    "murphy_usg": "positivo",
                },
                "coledoco": {
                    "calibre_mm": 4,
                    "status": "normal",
                    "dilatado": False,
                },
                "vias_biliares_intrahepaticas": {
                    "dilatadas": False,
                },
                "figado": {"status": "normal"},
                "pancreas": {"status": "sem alterações visíveis"},
            },
        },
    },
}

DIAGNOSIS = {
    "diagnostico_principal": {
        "codigo_CID10": "K80.2",
        "descricao": "Calculose da vesícula biliar sem colecistite",
    },
    "diagnosticos_secundarios": [
        {"codigo_CID10": "I10", "descricao": "Hipertensão essencial (primária)"},
        {"codigo_CID10": "E11", "descricao": "Diabetes mellitus tipo 2"},
        {"codigo_CID10": "E78.0", "descricao": "Hipercolesterolemia pura"},
    ],
}

TREATMENT_PLAN = {
    "indicacao_cirurgica": True,
    "procedimento_proposto": "Colecistectomia videolaparoscópica eletiva",
    "justificativa": "Colelitíase sintomática com cólicas biliares de repetição, refratária ao tratamento conservador",
    "urgencia": "Eletiva",
    "proximo_passo": "Avaliação pré-operatória e risco cirúrgico",
    "consulta_retorno": date(2025, 12, 22),
}
