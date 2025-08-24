from ortools.sat.python import cp_model
import pandas as pd
from tabulate import tabulate

# Constantes globais
DAYS = ["Seg", "Ter", "Qua", "Qui", "Sex"]
PERIODS = ["Tarde", "Noite"]
SLOTS_PER_PERIOD = 5

def criar_materias():
    """Cria e retorna o dicionário de matérias com suas configurações e professores."""
    return {
        "ART_rafa":      {"name": "Artes",              "per_week": 2, "professor": "Rafa",         "restricao_periodo": None,    "dias_permitidos": None},
        "ART_naju":      {"name": "Artes",              "per_week": 2, "professor": "Naju",         "restricao_periodo": None,    "dias_permitidos": None},
        "BIO_lucas":     {"name": "Biologia",           "per_week": 1, "professor": "Lucas",        "restricao_periodo": None,    "dias_permitidos": None},
        "BIO_saulo":     {"name": "Biologia",           "per_week": 1, "professor": "Saulo",        "restricao_periodo": None,    "dias_permitidos": None},
        "BIO_joao":      {"name": "Biologia",           "per_week": 2, "professor": "João",         "restricao_periodo": None,    "dias_permitidos": None},
        "FIL_gabriel":   {"name": "Filosofia",          "per_week": 2, "professor": "Gabriel",      "restricao_periodo": None,    "dias_permitidos": None},
        "FIL_samuel":    {"name": "Filosofia",          "per_week": 2, "professor": "Samuel",       "restricao_periodo": None,    "dias_permitidos": None},
        "FIS_1_alisson": {"name": "Física",             "per_week": 2, "professor": "Alisson",      "restricao_periodo": None,    "dias_permitidos": None},
        "FIS_2_andre":   {"name": "Física",             "per_week": 2, "professor": "André",        "restricao_periodo": None,    "dias_permitidos": None},
        "GEOB_carlos":   {"name": "Geografia do Brasil","per_week": 1, "professor": "Carlos",       "restricao_periodo": None,    "dias_permitidos": None},
        "GEOB_graziela": {"name": "Geografia do Brasil","per_week": 1, "professor": "Graziela",     "restricao_periodo": None,    "dias_permitidos": None},
        "GEOG_carlos":   {"name": "Geografia Geral",    "per_week": 1, "professor": "Carlos",       "restricao_periodo": None,    "dias_permitidos": None},
        "GEOG_graziela": {"name": "Geografia Geral",    "per_week": 1, "professor": "Graziela",     "restricao_periodo": None,    "dias_permitidos": None},
        "GRA_melissa":   {"name": "Gramática",          "per_week": 2, "professor": "Melissa",      "restricao_periodo": None,    "dias_permitidos": None},
        "GRA_isa":       {"name": "Gramática",          "per_week": 2, "professor": "Isa",          "restricao_periodo": None,    "dias_permitidos": None},
        "HISG_macris":   {"name": "História Geral",     "per_week": 2, "professor": "Macris",       "restricao_periodo": None,    "dias_permitidos": None},
        "HISB_eduardo":  {"name": "História do Brasil", "per_week": 2, "professor": "Eduardo",      "restricao_periodo": None,    "dias_permitidos": None},
        "LIT_alex":      {"name": "Literatura",         "per_week": 2, "professor": "Alex",         "restricao_periodo": None,    "dias_permitidos": None},
        "LIT_gustavo":   {"name": "Literatura",         "per_week": 2, "professor": "Gustavo",      "restricao_periodo": None,    "dias_permitidos": None},
        "ING/ESP_T":     {"name": "Inglês/Espanhol",    "per_week": 1, "professor": "Mateus/Luana", "restricao_periodo": "Tarde", "dias_permitidos": None},
        "ING/ESP_N":     {"name": "Inglês/Espanhol",    "per_week": 1, "professor": "Mateus/Luana", "restricao_periodo": "Noite", "dias_permitidos": None},
        "MAT1_vinicius": {"name": "Matemática 1",       "per_week": 1, "professor": "Vinicius",     "restricao_periodo": "Tarde", "dias_permitidos": ["Ter", "Qua"]},
        "MAT2_vinicius": {"name": "Matemática 2",       "per_week": 1, "professor": "Vinicius",     "restricao_periodo": "Tarde", "dias_permitidos": ["Ter", "Qua"]},
        "MAT1_alice":    {"name": "Matemática 1",       "per_week": 1, "professor": "Alice",        "restricao_periodo": "Noite", "dias_permitidos": None},
        "MAT2_alice":    {"name": "Matemática 2",       "per_week": 1, "professor": "Alice",        "restricao_periodo": "Noite", "dias_permitidos": None},
        "QUI_luiz":      {"name": "Química",            "per_week": 1, "professor": "Luiz",         "restricao_periodo": None,    "dias_permitidos": None},
        "QUI_tiago":     {"name": "Química",            "per_week": 1, "professor": "Tiago",        "restricao_periodo": None,    "dias_permitidos": None},
        "QUI1_rai":      {"name": "Química 1",          "per_week": 1, "professor": "Raí",          "restricao_periodo": None,    "dias_permitidos": None},
        "QUI2_rai":      {"name": "Química 2",          "per_week": 1, "professor": "Raí",          "restricao_periodo": None,    "dias_permitidos": None},
        "RED_manu":      {"name": "Redação",            "per_week": 1, "professor": "Manu",         "restricao_periodo": None,    "dias_permitidos": None},
        "RED_larissa":   {"name": "Redação",            "per_week": 1, "professor": "Larissa",      "restricao_periodo": None,    "dias_permitidos": None},
        "RED_laura":     {"name": "Redação",            "per_week": 1, "professor": "Laura",        "restricao_periodo": None,    "dias_permitidos": None},
        "RED_rebecca":   {"name": "Redação",            "per_week": 1, "professor": "Rebecca",      "restricao_periodo": None,    "dias_permitidos": None},
        "SOC_iasmin":    {"name": "Sociologia",         "per_week": 1, "professor": "Iasmin",       "restricao_periodo": None,    "dias_permitidos": None},
        "SOC_natalia":   {"name": "Sociologia",         "per_week": 2, "professor": "Natalia",      "restricao_periodo": None,    "dias_permitidos": None},
        "SOC_ligia":     {"name": "Sociologia",         "per_week": 1, "professor": "Ligia",        "restricao_periodo": None,    "dias_permitidos": None}
    }

def gerar_slots():
    """Gera todos os slots disponíveis (50 slots)."""
    slots = []
    for d in DAYS:
        for p in PERIODS:
            for i in range(SLOTS_PER_PERIOD):
                slots.append((d, p, i))
    return slots

def criar_horarios():
    """Cria a lista de horários para exibição."""
    horarios_tarde = [
        "14:00 - 14:40",
        "14:40 - 15:20", 
        "15:20 - 16:00",
        "16:20 - 17:00",
        "17:00 - 17:40"
    ]
    horarios_noite = [
        "19:00 - 19:40",
        "19:40 - 20:20",
        "20:20 - 21:00", 
        "21:20 - 22:00",
        "22:00 - 22:40"
    ]
    
    horarios = []
    for period in PERIODS:
        if period == "Tarde":
            horarios.extend(horarios_tarde)
        else:
            horarios.extend(horarios_noite)
    return horarios

def criar_modelo_otimizacao(subjects, slots):
    """Cria e configura o modelo de otimização com restrições de professores e dias."""
    model = cp_model.CpModel()
    
    # Variável: qual matéria está no slot
    subject_ids = list(range(len(subjects)))
    assign = [model.NewIntVarFromDomain(cp_model.Domain.FromValues(subject_ids), f"slot_{i}")
              for i in range(len(slots))]
    
    # Restrições por matéria/professor
    for subj_index, subj_key in enumerate(subjects.keys()):
        per_week = subjects[subj_key]["per_week"]  # Mudou de per_period para per_week
        restricao_periodo = subjects[subj_key].get("restricao_periodo")
        dias_permitidos = subjects[subj_key].get("dias_permitidos")
        
        # Restrições de dias específicos
        if dias_permitidos:
            for si, s in enumerate(slots):
                if s[0] not in dias_permitidos:  # s[0] é o dia
                    model.Add(assign[si] != subj_index)
        
        # Restrições de período específico
        if restricao_periodo:
            for si, s in enumerate(slots):
                if s[1] != restricao_periodo:  # s[1] é o período
                    model.Add(assign[si] != subj_index)
        
        # Contagem total de aulas por semana (todos os slots da semana)
        vars_total = []
        for si, s in enumerate(slots):
            # Verificar se o slot está dentro das restrições
            slot_valido = True
            
            if dias_permitidos and s[0] not in dias_permitidos:
                slot_valido = False
            
            if restricao_periodo and s[1] != restricao_periodo:
                slot_valido = False
            
            if slot_valido:
                # bool: slot == subj_index
                b = model.NewBoolVar(f"{subj_key}_total_{s[0]}_{s[1]}_{s[2]}")
                model.Add(assign[si] == subj_index).OnlyEnforceIf(b)
                model.Add(assign[si] != subj_index).OnlyEnforceIf(b.Not())
                vars_total.append(b)
        
        # Garantir que o professor tenha exatamente per_week aulas na semana
        model.Add(sum(vars_total) == per_week)
    
    # Objetivo: apenas encontrar uma solução válida
    model.Maximize(0)
    
    return model, assign

def resolver_modelo(model):
    """Resolve o modelo de otimização."""
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = 30
    solver.parameters.num_search_workers = 8
    
    resultado = solver.Solve(model)
    return solver, resultado

def extrair_dados_horario(solver, assign, slots, subjects):
    """Extrai os dados do horário a partir da solução incluindo professores."""
    schedule_data = {day: [] for day in DAYS}
    
    # Preencher os dados
    for period in PERIODS:
        for slot_num in range(SLOTS_PER_PERIOD):
            for day in DAYS:
                # Encontrar o slot correspondente
                materia_encontrada = ""
                for si, s in enumerate(slots):
                    if s[0] == day and s[1] == period and s[2] == slot_num:
                        subj_idx = solver.Value(assign[si])
                        subj_key = list(subjects.keys())[subj_idx]
                        materia = subjects[subj_key]['name']
                        professor = subjects[subj_key]['professor']
                        materia_encontrada = f"{materia}\n({professor})"
                        break
                schedule_data[day].append(materia_encontrada)
    
    return schedule_data

def preparar_dados_tabela(schedule_data, horarios):
    """Prepara os dados para exibição em tabela com linha vazia entre períodos."""
    table_data = []
    for i, horario in enumerate(horarios):
        row = [horario]
        for day in DAYS:
            row.append(schedule_data[day][i])
        table_data.append(row)
        
        # Adicionar linha vazia após o último slot da tarde (índice 4)
        if i == 4:  # Após tarde5 (índice 4)
            empty_row = [""] + [""] * len(DAYS)
            table_data.append(empty_row)
    
    return table_data

def exibir_horario_principal(table_data):
    """Exibe a tabela principal do horário."""
    print("\n🎓 HORÁRIO DE AULAS DO CURSINHO 🎓\n")
    
    headers = ["Horário"] + DAYS
    print(tabulate(table_data, headers=headers, tablefmt="fancy_grid", stralign="center"))

def calcular_resumo_materias(solver, assign, slots, subjects):
    """Calcula o resumo de aulas por matéria incluindo professores."""
    materia_count = {}
    for si, s in enumerate(slots):
        subj_idx = solver.Value(assign[si])
        subj_key = list(subjects.keys())[subj_idx]
        materia = subjects[subj_key]['name']
        professor = subjects[subj_key]['professor']
        periodo = s[1]
        
        # Chave única combinando matéria e professor
        chave_materia = f"{materia} ({professor})"
        
        if chave_materia not in materia_count:
            materia_count[chave_materia] = {'Tarde': 0, 'Noite': 0, 'Total': 0}
        
        materia_count[chave_materia][periodo] += 1
        materia_count[chave_materia]['Total'] += 1
    
    return materia_count

def exibir_resumo_materias(materia_count):
    """Exibe o resumo de aulas por matéria em ordem alfabética."""
    print("\n📊 RESUMO POR MATÉRIA 📊\n")
    
    # Preparar dados do resumo para tabulate
    resumo_data = []
    for materia, counts in sorted(materia_count.items(), key=lambda x: x[0]):
        resumo_data.append([materia, counts['Tarde'], counts['Noite'], counts['Total']])
    
    # Exibir resumo com fancy grid
    resumo_headers = ["Matéria", "Tarde", "Noite", "Total"]
    print(tabulate(resumo_data, headers=resumo_headers, tablefmt="fancy_grid", stralign="center"))

def configurar_pandas():
    """Configura as opções do pandas para melhor exibição."""
    pd.set_option('display.max_columns', None)
    pd.set_option('display.width', None)
    pd.set_option('display.max_colwidth', 18)

def main():
    """Função principal que coordena todo o processo."""
    print("🚀 Gerando horário do cursinho...")
    
    # Configurações iniciais
    configurar_pandas()
    
    # Criar dados base
    subjects = criar_materias()
    slots = gerar_slots()
    horarios = criar_horarios()
    
    # Criar e resolver modelo de otimização
    model, assign = criar_modelo_otimizacao(subjects, slots)
    solver, resultado = resolver_modelo(model)
    
    # Verificar se encontrou solução
    if resultado in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print("✅ Horário gerado com sucesso!\n")
        
        # Extrair e processar dados
        schedule_data = extrair_dados_horario(solver, assign, slots, subjects)
        table_data = preparar_dados_tabela(schedule_data, horarios)
        
        # Exibir resultados
        exibir_horario_principal(table_data)
        
        # Calcular e exibir resumo
        materia_count = calcular_resumo_materias(solver, assign, slots, subjects)
        exibir_resumo_materias(materia_count)
        
        print(f"\n📈 Estatísticas:")
        print(f"   • Total de slots: {len(slots)}")
        print(f"   • Total de matérias: {len(subjects)}")
        print(f"   • Slots por período: {len(slots) // 2}")
        
    else:
        print("❌ Não foi possível gerar horário com as restrições.")

if __name__ == "__main__":
    main()
