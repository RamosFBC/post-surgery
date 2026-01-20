"""
Primeira Consulta Pós-Operatória Ambulatorial
Paciente: Maria Helena Santos Oliveira
Data: 06/01/2026 (10 dias pós-operatório)
"""

from datetime import date, datetime

CONSULTATION_INFO = {
    "tipo": "Consulta Pós-Operatória de Retorno",
    "data": date(2026, 1, 6),
    "dia_pos_operatorio": 10,
    "paciente": "Maria Helena Santos Oliveira",
    "procedimento_realizado": "Colecistectomia Videolaparoscópica (27/12/2025)",
    "medico": "Dr. Ricardo Mendes - CRM-SP 123456",
}

CLINICAL_NOTES = """
CONSULTA PÓS-OPERATÓRIA - RETORNO
Data: 06/01/2026
Médico: Dr. Ricardo Mendes - CRM-SP 123456

SUBJETIVO:
Paciente retorna para avaliação de 10 dias pós colecistectomia videolaparoscópica. 
Refere boa evolução geral. Teve dor leve nas incisões nos primeiros 5 dias, controlada 
com analgésicos prescritos. Atualmente, sem dor ou apenas desconforto mínimo ocasional.
Alimentação: conseguiu seguir dieta leve conforme orientado, sem intolerância. 
Evacuando normalmente, sem alterações. Nega febre, náuseas ou vômitos desde a alta.
Retomou atividades leves domésticas há 3 dias.

OBJETIVO:
- Estado geral: Bom, lúcida, orientada, corada, hidratada
- PA: 126/78 mmHg | FC: 70 bpm | Peso: 77,5kg (perdeu 0,5kg)
- Feridas operatórias:
  * Incisão umbilical: Cicatrização adequada, sem sinais flogísticos, bordas bem coaptadas
  * Incisão subxifóide: Cicatrização adequada, sem alterações
  * Incisões laterais: Cicatrização adequada, sem alterações
  * Ausência de hematomas, seromas ou deiscências
- Abdome: Flácido, indolor à palpação, sem massas, RHA+

RESULTADO DO ANATOMOPATOLÓGICO:
Recebido laudo AP-2025-45678:
"Vesícula biliar medindo 8,5 x 3,0 cm, contendo múltiplos cálculos (aproximadamente 18), 
de coloração amarelo-esverdeada, facetados, o maior medindo 1,5 cm.
Mucosa com áreas de espessamento focal.
Diagnóstico: Colecistite crônica calculosa. Ausência de malignidade."

AVALIAÇÃO:
PO10 de colecistectomia VLP, evoluindo sem intercorrências. 
Feridas em boa cicatrização. Anatomopatológico confirmou colecistite crônica calculosa,
sem sinais de malignidade.

CONDUTA:
1. Alta do acompanhamento cirúrgico
2. Liberação gradual para atividades normais
3. Pode progressivamente voltar à dieta habitual (orientar moderação com gorduras nas
   primeiras semanas, mas não há mais restrição específica)
4. Exercícios físicos liberados após 30 dias da cirurgia (a partir de 27/01/2026)
5. Manter acompanhamento com médico assistente (endocrinologista/clínico) para 
   controle de HAS e DM2
6. Protetor solar nas cicatrizes por 3 meses

ORIENTAÇÕES FINAIS FORNECIDAS:
- Explicado resultado do anatomopatológico (benigno)
- Explicado que pode haver período de adaptação digestiva (2-4 semanas) com 
  possível intolerância a gorduras, que tende a melhorar
- Orientado que não há mais vesícula para formar cálculos
- Pode procurar o serviço se qualquer intercorrência futura

ALTA DO ACOMPANHAMENTO: Sim
Retorno com cirurgião: Apenas se necessário

Dr. Ricardo Mendes - CRM-SP 123456
"""

EXAM_DATA = {
    "sinais_vitais": {
        "data_hora": datetime(2026, 1, 6, 14, 30),
        "PA": {"sistolica": 126, "diastolica": 78},
        "FC": 70,
        "peso_kg": 77.5,
    },
    "avaliacao_feridas": {
        "umbilical": {"cicatrizacao": "Adequada", "complicacoes": None},
        "subxifoide": {"cicatrizacao": "Adequada", "complicacoes": None},
        "laterais": {"cicatrizacao": "Adequada", "complicacoes": None},
        "pontos": "Absorvidos/em absorção",
        "liberacao_curativo": True,
    },
    "anatomopatologico": {
        "numero_exame": "AP-2025-45678",
        "data_laudo": date(2026, 1, 3),
        "material": "Vesícula biliar",
        "macroscopia": {
            "dimensoes": "8,5 x 3,0 cm",
            "calculos": {"numero": 18, "maior_cm": 1.5, "tipo": "facetados amarelo-esverdeados"},
            "mucosa": "Espessamento focal",
        },
        "microscopia": "Mucosa com infiltrado inflamatório crônico linfoplasmocitário. "
                       "Fibrose da parede. Ausência de atipias ou malignidade.",
        "diagnostico": "Colecistite crônica calculosa",
        "malignidade": False,
    },
}

OUTCOME = {
    "status": "Alta do acompanhamento cirúrgico",
    "complicacoes": None,
    "resultado": "Sucesso - recuperação completa",
    "orientacoes_finais": {
        "dieta": "Liberação gradual, moderação com gorduras por 2-4 semanas",
        "atividades": "Liberadas gradualmente; exercícios intensos após 27/01/2026",
        "trabalho": "Pode retornar",
        "cicatrizes": "Protetor solar por 3 meses",
        "seguimento": "Com clínico/endocrinologista para HAS e DM2",
    },
    "retorno_cirurgiao": "Somente se necessário (intercorrências)",
}
