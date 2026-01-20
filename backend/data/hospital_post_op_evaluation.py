"""
Avaliação Pós-Operatória Imediata - Internação Hospitalar
Paciente: Maria Helena Santos Oliveira
Data da Cirurgia: 27/12/2025
"""

from datetime import date, datetime, timedelta

SURGERY_INFO = {
    "paciente": "Maria Helena Santos Oliveira",
    "data_cirurgia": date(2025, 12, 27),
    "procedimento_realizado": "Colecistectomia Videolaparoscópica",
    "codigo_procedimento": "04.07.02.006-6",
    "cirurgiao": "Dr. Ricardo Mendes - CRM-SP 123456",
    "primeiro_auxiliar": "Dr. Bruno Ferreira - CRM-SP 234567",
    "anestesista": "Dra. Patrícia Yamamoto - CRM-SP 789012",
    "instrumentador": "Téc. Enf. Carolina Lima - COREN-SP 456789",
    "hospital": "Hospital São Luiz - Unidade Morumbi",
}

OPERATIVE_REPORT = """
RELATÓRIO CIRÚRGICO

DATA: 27/12/2025
INÍCIO: 08:15h | TÉRMINO: 09:42h
TEMPO CIRÚRGICO: 1 hora e 27 minutos

PROCEDIMENTO: Colecistectomia Videolaparoscópica

ANESTESIA: Geral balanceada (indução com Propofol + Fentanil, manutenção com Sevoflurano)
Intubação orotraqueal sem intercorrências.

POSIÇÃO: Decúbito dorsal horizontal, membros superiores junto ao corpo.

TÉCNICA OPERATÓRIA:
1. Antissepsia com clorexidina alcoólica e colocação de campos estéreis.

2. Confecção de pneumoperitônio pela técnica de Hasson (open technique) através de 
   incisão umbilical de 12mm. Pressão intra-abdominal mantida em 12mmHg.

3. Introdução da óptica de 30 graus e inspeção da cavidade:
   - Vesícula biliar distendida, com parede espessada
   - Múltiplos cálculos visíveis através da parede
   - Sem sinais de perfuração ou peritonite
   - Demais estruturas abdominais sem alterações macroscópicas

4. Inserção de trocartes acessórios:
   - 10mm subxifoideo
   - 5mm flanco direito linha hemiclavicular
   - 5mm flanco direito linha axilar anterior

5. Tração da vesícula biliar pelo fundo e infundíbulo.

6. Dissecção do triângulo de Calot com identificação e isolamento das estruturas:
   - Ducto cístico identificado
   - Artéria cística identificada
   - Visão crítica de segurança (Critical View of Safety) obtida
   - Ducto colédoco e ducto hepático comum visualizados e preservados

7. Clipagem do ducto cístico com 2 clipes proximais e 1 distal (clipes de titânio).

8. Clipagem da artéria cística com 2 clipes proximais e 1 distal.

9. Secção do ducto cístico e artéria cística entre os clipes.

10. Dissecção retrógrada da vesícula biliar do seu leito hepático com 
    eletrocautério monopolar (hook).

11. Revisão da hemostasia do leito hepático - sem sangramento ativo.

12. Retirada da vesícula biliar pela incisão umbilical utilizando endobag.

13. Revisão da cavidade - sem sangramento, sem extravasamento biliar.

14. Desinsuflação do pneumoperitônio sob visão direta.

15. Fechamento da aponeurose umbilical com Vicryl 0.

16. Síntese da pele com pontos subdérmicos de Monocryl 4-0.

PEÇA CIRÚRGICA: Vesícula biliar contendo múltiplos cálculos (aproximadamente 15-20), 
o maior com cerca de 15mm. Encaminhada para exame anatomopatológico.

SANGRAMENTO ESTIMADO: < 50 mL

INTERCORRÊNCIAS: Nenhuma

ANTIBIOTICOPROFILAXIA: Cefazolina 2g IV (dose única na indução)

CONCLUSÃO: Procedimento realizado sem intercorrências. 
Paciente encaminhada à RPA em boas condições.

Dr. Ricardo Mendes - CRM-SP 123456
"""

CLINICAL_NOTES = """
EVOLUÇÃO PÓS-OPERATÓRIA IMEDIATA
Data: 27/12/2025 - 14:00h
Local: Enfermaria Cirúrgica - Leito 412

SUBJETIVO:
Paciente no POI (pós-operatório imediato) de colecistectomia videolaparoscópica, acordada, 
lúcida e orientada. Refere dor leve em região de feridas operatórias (2/10 na escala visual 
analógica). Sem náuseas ou vômitos no momento. Nega outras queixas.

OBJETIVO:
- Estado geral: Bom
- Nível de consciência: Glasgow 15
- PA: 128/78 mmHg | FC: 76 bpm | FR: 16 irpm | SpO2: 98% em ar ambiente | Tax: 36,2°C
- Feridas operatórias: Curativos limpos e secos, sem sinais flogísticos
- Abdome: Levemente distendido (pneumoperitônio residual esperado), ruídos hidroaéreos 
  presentes, dor leve à palpação em trajeto dos trocartes, sem sinais de irritação peritoneal
- Diurese: Sonda vesical de demora com débito de 400mL de urina clara desde o intraoperatório
- Membros inferiores: Sem edema, meias de compressão elástica em uso

AVALIAÇÃO:
POI de colecistectomia videolaparoscópica, evoluindo bem, sem intercorrências.
Controle álgico adequado. Estável hemodinamicamente.

PLANO:
1. Dieta zero até 6h pós-operatório, depois dieta líquida se boa aceitação
2. Hidratação venosa: SF 0,9% 1500mL + SG 5% 500mL em 24h
3. Analgesia: Dipirona 1g IV 6/6h + Tramadol 50mg IV se dor (SOS)
4. Ondansetrona 4mg IV 8/8h para profilaxia de náuseas
5. Enoxaparina 40mg SC às 20h (profilaxia TEV)
6. Deambulação precoce assim que possível
7. Retirar sonda vesical após deambular
8. Controle de sinais vitais 4/4h
9. Observar débito de dreno se presente (não deixado dreno neste caso)

Dr. Bruno Ferreira - CRM-SP 234567
"""

POST_OP_ORDERS = {
    "dieta": {
        "tipo": "Progressão",
        "sequencia": [
            {"periodo": "0-6h pós-op", "dieta": "Zero"},
            {"periodo": "6-12h pós-op", "dieta": "Líquida clara"},
            {"periodo": "12-24h pós-op", "dieta": "Líquida completa"},
            {"periodo": "> 24h", "dieta": "Branda"},
        ],
    },
    "hidratacao": {
        "solucao": "SF 0,9% 1500mL + SG 5% 500mL",
        "velocidade": "83 mL/h",
        "duracao": "24h",
    },
    "medicacoes": [
        {
            "medicamento": "Dipirona",
            "dose": "1g",
            "via": "IV",
            "frequencia": "6/6h",
            "indicacao": "Analgesia",
        },
        {
            "medicamento": "Tramadol",
            "dose": "50mg",
            "via": "IV",
            "frequencia": "SOS (se dor > 4)",
            "indicacao": "Analgesia resgate",
        },
        {
            "medicamento": "Ondansetrona",
            "dose": "4mg",
            "via": "IV",
            "frequencia": "8/8h",
            "indicacao": "Antiemético",
        },
        {
            "medicamento": "Omeprazol",
            "dose": "40mg",
            "via": "IV",
            "frequencia": "1x/dia",
            "indicacao": "Proteção gástrica",
        },
        {
            "medicamento": "Enoxaparina",
            "dose": "40mg",
            "via": "SC",
            "frequencia": "1x/dia às 20h",
            "indicacao": "Profilaxia TEV",
        },
    ],
    "cuidados_enfermagem": [
        "Controle de SSVV 4/4h",
        "Controle de diurese",
        "Observar curativos",
        "Deambulação precoce",
        "Meias de compressão elástica contínuas",
    ],
}

EXAM_DATA = {
    "sinais_vitais": {
        "data_hora": datetime(2025, 12, 27, 14, 0),
        "PA": {"sistolica": 128, "diastolica": 78, "unidade": "mmHg"},
        "FC": {"valor": 76, "unidade": "bpm"},
        "FR": {"valor": 16, "unidade": "irpm"},
        "SpO2": {"valor": 98, "unidade": "%", "suporte_O2": "Ar ambiente"},
        "temperatura": {"valor": 36.2, "unidade": "°C"},
        "dor_EVA": {"valor": 2, "escala": "0-10"},
    },
    "laboratorio_pos_op": {
        "data_coleta": datetime(2025, 12, 27, 16, 0),
        "hemograma": {
            "hemoglobina": {"valor": 12.8, "unidade": "g/dL", "referencia": "12.0-16.0", "status": "normal"},
            "hematocrito": {"valor": 38.5, "unidade": "%", "referencia": "36-46", "status": "normal"},
            "leucocitos": {"valor": 9800, "unidade": "/mm³", "referencia": "4000-11000", "status": "normal (leucocitose reacional pós-op esperada)"},
        },
        "glicemia": {
            "glicemia_capilar": {"valor": 142, "unidade": "mg/dL", "status": "elevado (estresse cirúrgico)"},
        },
    },
    "anestesia": {
        "surgical_apgar_score": {
            "blood_loss": {"pontos": 3, "descricao": "< 100mL"},
            "lowest_MAP": {"pontos": 3, "descricao": "> 70 mmHg"},
            "lowest_HR": {"pontos": 3, "descricao": "56-65 bpm"},
            "total": 9,
            "interpretacao": "Baixo risco de complicação maior (score 9-10)",
        },
        "tempo_anestesia": "1h 52min",
        "recuperacao_anestesica": {
            "tempo_RPA": "45 minutos",
            "aldrete_entrada": 8,
            "aldrete_saida": 10,
            "intercorrencias": "Nenhuma",
        },
    },
}

INTRAOPERATIVE_DATA = {
    "hora_inicio_anestesia": datetime(2025, 12, 27, 7, 50),
    "hora_inicio_cirurgia": datetime(2025, 12, 27, 8, 15),
    "hora_fim_cirurgia": datetime(2025, 12, 27, 9, 42),
    "hora_fim_anestesia": datetime(2025, 12, 27, 9, 55),
    "duracao_cirurgia_min": 87,
    "sangramento_estimado_ml": 50,
    "diurese_intraop_ml": 200,
    "balanco_hidrico_ml": 800,  # entrada - saída
    "conversao_laparotomia": False,
    "intercorrencias": None,
    "peca_cirurgica": {
        "descricao": "Vesícula biliar com múltiplos cálculos",
        "enviada_anatomopatologico": True,
        "numero_exame": "AP-2025-45678",
    },
}
