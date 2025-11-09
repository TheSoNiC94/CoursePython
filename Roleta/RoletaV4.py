import random
import time
import sys

# Dicionário global para armazenar estatísticas de todos os jogadores
todos_os_jogadores = {}

# Configurações da Roleta
NUMEROS_ROLETTA = list(range(37)) # 0 a 36
CORES_NUMEROS = {0: "verde"}
for i in range(1, 37):
    if i % 2 == 0:
        CORES_NUMEROS[i] = "preto"
    else:
        CORES_NUMEROS[i] = "vermelho"

# Pagamentos das apostas
PAGAMENTOS = {
    "numero": 35, # Paga 35x a aposta (36x total com o retorno da aposta)
    "cor": 1,     # Paga 1x a aposta (2x total)
    "par_impar": 1,
    "coluna": 2,  # Paga 2x a aposta
    "duzia": 2,   # Paga 2x a aposta
    "meia": 1,    # Paga 1x a aposta (1-18 ou 19-36)
}

def animar_roleta():
    simbolos = ['|', '/', '-', '\\']
    sys.stdout.write("A roleta está a rodar: ")
    sys.stdout.flush()
    for i in range(20):
        sys.stdout.write('\b' + simbolos[i % len(simbolos)])
        sys.stdout.flush()
        time.sleep(0.15)
    sys.stdout.write('\b \b')
    print()

def configurar_utilizador():
    while True:
        nome = input("Digite seu nome: ").strip()
        if nome:
            break
        else:
            print("O nome não pode ser vazio.")
    if nome not in todos_os_jogadores:
        todos_os_jogadores[nome] = {
            "jogos": 0,
            "vitorias": 0,
            "derrotas": 0,
            "saldo": 1000, # Saldo inicial para o jogador
            "historico_resultados": [], # Armazena os números sorteados
            "historico_apostas": [] # Armazena as apostas feitas e seus resultados
        }
        print(f"Bem-vindo, {nome}! Você começou com {todos_os_jogadores[nome]['saldo']} fichas.")
    else:
        print(f"Bem-vindo de volta, {nome}! Seu saldo atual é de {todos_os_jogadores[nome]['saldo']} fichas.")
    return nome

def mostrar_menu():
    print("\n--- MENU ---")
    print("1. Jogar Roleta")
    print("2. Ver Estatísticas")
    print("3. Configurar Utilizador")
    print("4. Sair")

def fazer_aposta(saldo_atual):
    apostas = []
    tipos_aposta = {
        "1": "Número (0-36)",
        "2": "Cor (vermelho/preto)",
        "3": "Par/Ímpar",
        "4": "Dúzia (1-12, 13-24, 25-36)",
        "5": "Coluna (1ª, 2ª, 3ª)",
        "6": "Meia (1-18, 19-36)"
    }

    while True:
        print(f"\nSeu saldo atual: {saldo_atual} fichas.")
        print("Tipos de aposta disponíveis:")
        for key, value in tipos_aposta.items():
            print(f"{key}. {value}")
        print("0. Terminar apostas e girar a roleta")

        escolha_tipo = input("Escolha o tipo de aposta (0 para finalizar): ").strip()

        if escolha_tipo == "0":
            if not apostas:
                print("Você deve fazer pelo menos uma aposta para girar a roleta.")
                continue
            break
        
        if escolha_tipo not in tipos_aposta:
            print("Opção inválida. Por favor, escolha uma das opções.")
            continue

        tipo_aposta_str = tipos_aposta[escolha_tipo]
        print(f"Você escolheu: {tipo_aposta_str}")

        valor_aposta = 0
        while True:
            try:
                valor_aposta = int(input("Quanto você quer apostar? ").strip())
                if valor_aposta <= 0:
                    print("A aposta deve ser um valor positivo.")
                elif valor_aposta > saldo_atual:
                    print(f"Saldo insuficiente. Você tem {saldo_atual} fichas.")
                else:
                    break
            except ValueError:
                print("Valor inválido. Digite um número inteiro.")
        
        detalhe_aposta = None
        if escolha_tipo == "1": # Número
            while True:
                try:
                    num = int(input("Aposte em qual número (0-36)? ").strip())
                    if 0 <= num <= 36:
                        detalhe_aposta = num
                        break
                    else:
                        print("Número inválido. Digite entre 0 e 36.")
                except ValueError:
                    print("Entrada inválida. Digite um número.")
        
        elif escolha_tipo == "2": # Cor
            while True:
                cor = input("Aposte na cor (vermelho/preto)? ").lower().strip()
                if cor in ["vermelho", "preto"]:
                    detalhe_aposta = cor
                    break
                else:
                    print("Cor inválida. Escolha 'vermelho' ou 'preto'.")
        
        elif escolha_tipo == "3": # Par/Ímpar
            while True:
                par_impar = input("Aposte em (par/impar)? ").lower().strip()
                if par_impar in ["par", "impar"]:
                    detalhe_aposta = par_impar
                    break
                else:
                    print("Escolha inválida. Escolha 'par' ou 'impar'.")

        elif escolha_tipo == "4": # Dúzia
            while True:
                duzia = input("Aposte na dúzia (1, 2, 3 - para 1-12, 13-24, 25-36, respetivamente)? ").strip()
                if duzia in ["1", "2", "3"]:
                    detalhe_aposta = int(duzia)
                    break
                else:
                    print("Dúzia inválida. Escolha '1', '2' ou '3'.")

        elif escolha_tipo == "5": # Coluna
            while True:
                coluna = input("Aposte na coluna (1, 2, 3)? ").strip()
                if coluna in ["1", "2", "3"]:
                    detalhe_aposta = int(coluna)
                    break
                else:
                    print("Coluna inválida. Escolha '1', '2' ou '3'.")
        
        elif escolha_tipo == "6": # Meia
            while True:
                meia = input("Aposte na meia (1-18 ou 19-36)? ").lower().strip()
                if meia == "1-18":
                    detalhe_aposta = (1, 18)
                    break
                elif meia == "19-36":
                    detalhe_aposta = (19, 36)
                    break
                else:
                    print("Meia inválida. Escolha '1-18' ou '19-36'.")

        apostas.append({"tipo": escolha_tipo, "detalhe": detalhe_aposta, "valor": valor_aposta})
        saldo_atual -= valor_aposta
        print(f"Aposta adicionada: {tipo_aposta_str} ({detalhe_aposta}) com {valor_aposta} fichas.")
    
    return apostas

def jogar_roleta(nome):
    stats = todos_os_jogadores[nome]
    if stats['saldo'] <= 0:
        print("Você não tem fichas suficientes para jogar. Tente configurar outro usuário ou recarregar saldo.")
        return

    apostas = fazer_aposta(stats['saldo'])
    if not apostas:
        return # Nenhuma aposta feita, volta ao menu

    # Deduzir o valor total das apostas do saldo antes de girar
    for aposta in apostas:
        stats['saldo'] -= aposta['valor']

    animar_roleta()
    resultado_numero = random.randint(0, 36)
    resultado_cor = CORES_NUMEROS[resultado_numero]
    stats['historico_resultados'].append(resultado_numero)

    print(f"\n--- Resultado da Roleta: {resultado_numero} ({resultado_cor.upper()}) ---")
    
    ganhos_totais = 0
    perdas_totais = 0
    jogada_ganhou = False

    for aposta in apostas:
        tipo = aposta['tipo']
        detalhe = aposta['detalhe']
        valor = aposta['valor']
        ganho_aposta = 0

        print(f"Sua aposta: {tipo} ({detalhe}) - {valor} fichas. ", end="")

        if tipo == "1": # Número
            if resultado_numero == detalhe:
                ganho_aposta = valor * PAGAMENTOS["numero"] + valor # Aposta original + ganho
                print(f"GANHOU! Você recebe {ganho_aposta} fichas.")
                jogada_ganhou = True
            else:
                print("PERDEU.")
                perdas_totais += valor
        
        elif tipo == "2": # Cor
            if resultado_numero != 0 and resultado_cor == detalhe:
                ganho_aposta = valor * PAGAMENTOS["cor"] + valor
                print(f"GANHOU! Você recebe {ganho_aposta} fichas.")
                jogada_ganhou = True
            else:
                print("PERDEU.")
                perdas_totais += valor
        
        elif tipo == "3": # Par/Ímpar
            if resultado_numero == 0:
                print("PERDEU (0 não é par nem ímpar).")
                perdas_totais += valor
            elif (resultado_numero % 2 == 0 and detalhe == "par") or \
                 (resultado_numero % 2 == 1 and detalhe == "impar"):
                ganho_aposta = valor * PAGAMENTOS["par_impar"] + valor
                print(f"GANHOU! Você recebe {ganho_aposta} fichas.")
                jogada_ganhou = True
            else:
                print("PERDEU.")
                perdas_totais += valor

        elif tipo == "4": # Dúzia
            ganhou_duzia = False
            if detalhe == 1 and 1 <= resultado_numero <= 12:
                ganhou_duzia = True
            elif detalhe == 2 and 13 <= resultado_numero <= 24:
                ganhou_duzia = True
            elif detalhe == 3 and 25 <= resultado_numero <= 36:
                ganhou_duzia = True
            
            if ganhou_duzia:
                ganho_aposta = valor * PAGAMENTOS["duzia"] + valor
                print(f"GANHOU! Você recebe {ganho_aposta} fichas.")
                jogada_ganhou = True
            else:
                print("PERDEU.")
                perdas_totais += valor

        elif tipo == "5": # Coluna
            ganhou_coluna = False
            if detalhe == 1 and resultado_numero % 3 == 1 and resultado_numero != 0: # 1, 4, 7, ...
                ganhou_coluna = True
            elif detalhe == 2 and resultado_numero % 3 == 2 and resultado_numero != 0: # 2, 5, 8, ...
                ganhou_coluna = True
            elif detalhe == 3 and resultado_numero % 3 == 0 and resultado_numero != 0: # 3, 6, 9, ...
                ganhou_coluna = True
            
            if ganhou_coluna:
                ganho_aposta = valor * PAGAMENTOS["coluna"] + valor
                print(f"GANHOU! Você recebe {ganho_aposta} fichas.")
                jogada_ganhou = True
            else:
                print("PERDEU.")
                perdas_totais += valor
        
        elif tipo == "6": # Meia
            ganhou_meia = False
            if detalhe == (1, 18) and 1 <= resultado_numero <= 18:
                ganhou_meia = True
            elif detalhe == (19, 36) and 19 <= resultado_numero <= 36:
                ganhou_meia = True
            
            if ganhou_meia:
                ganho_aposta = valor * PAGAMENTOS["meia"] + valor
                print(f"GANHOU! Você recebe {ganho_aposta} fichas.")
                jogada_ganhou = True
            else:
                print("PERDEU.")
                perdas_totais += valor

        ganhos_totais += ganho_aposta
        stats['saldo'] += ganho_aposta # Adiciona o ganho ao saldo

    stats['jogos'] += 1
    if jogada_ganhou:
        stats['vitorias'] += 1
    else:
        stats['derrotas'] += 1
    
    print(f"\n--- Resumo da Jogada ---")
    print(f"Saldo anterior: {stats['saldo'] - ganhos_totais + sum(ap['valor'] for ap in apostas)} fichas") # Isso é um pouco confuso para mostrar o saldo anterior, pode ser simplificado.
    print(f"Total apostado: {sum(ap['valor'] for ap in apostas)} fichas")
    print(f"Ganhos totais nesta rodada: {ganhos_totais} fichas")
    print(f"Seu saldo atual: {stats['saldo']} fichas.")
    
    # Armazenar histórico de apostas e resultados
    stats['historico_apostas'].append({
        "resultado_numero": resultado_numero,
        "apostas_feitas": apostas,
        "ganhos_nesta_rodada": ganhos_totais
    })

def mostrar_estatisticas_jogador(nome):
    stats = todos_os_jogadores[nome]
    print(f"\n--- Estatísticas de {nome} ---")
    print(f"Saldo Atual: {stats['saldo']} fichas")
    print(f"Jogos jogados: {stats['jogos']}")
    print(f"Vitórias: {stats['vitorias']}")
    print(f"Derrotas: {stats['derrotas']}")
    
    if stats['jogos'] > 0:
        perc_vit = (stats['vitorias'] / stats['jogos']) * 100
        perc_der = (stats['derrotas'] / stats['jogos']) * 100
        print(f"Percentual de Vitórias: {perc_vit:.2f}%")
        print(f"Percentual de Derrotas: {perc_der:.2f}%")
    else:
        print("Sem jogos jogados ainda.")

    print("\n--- Histórico dos Últimos 10 Resultados ---")
    if stats['historico_resultados']:
        for i, res in enumerate(reversed(stats['historico_resultados'][-10:])):
            print(f"{len(stats['historico_resultados']) - i}. {res} ({CORES_NUMEROS[res]})")
    else:
        print("Nenhum resultado sorteado ainda.")

def mostrar_todos_estatisticas():
    print("\n--- Estatísticas de Todos os Jogadores ---")
    total_jogos = 0
    total_vitorias = 0
    total_derrotas = 0
    total_saldo_geral = 0
    
    freq_numeros = {i:0 for i in range(37)}
    total_resultados_geral = 0

    for jogador, stats in todos_os_jogadores.items():
        jogos = stats['jogos']
        vitorias = stats['vitorias']
        derrotas = stats['derrotas']
        saldo = stats['saldo']
        
        total_jogos += jogos
        total_vitorias += vitorias
        total_derrotas += derrotas
        total_saldo_geral += saldo

        print(f"\nJogador: {jogador}")
        print(f"  Saldo: {saldo} fichas")
        print(f"  Jogos jogados: {jogos}")
        print(f"  Vitórias: {vitorias}")
        print(f"  Derrotas: {derrotas}")
        
        if jogos > 0:
            perc_vit = (vitorias / jogos) * 100
            perc_der = (derrotas / jogos) * 100
            print(f"  Percentual de Vitórias: {perc_vit:.2f}%")
            print(f"  Percentual de Derrotas: {perc_der:.2f}%")
        else:
            print("  Sem jogos jogados ainda.")

        for num in stats['historico_resultados']:
            freq_numeros[num] += 1
            total_resultados_geral += 1

    print("\n--- Percentuais de Números Sorteados (Geral) ---")
    if total_resultados_geral > 0:
        for num in range(37):
            perc = (freq_numeros[num] / total_resultados_geral) * 100
            print(f"Número {num}: {perc:.2f}% ({freq_numeros[num]} vezes)")
    else:
        print("Ainda não há resultados sorteados.")

    print("\n--- Resumo Geral de Jogadores ---")
    print(f"Saldo Total de Fichas (todos os jogadores): {total_saldo_geral} fichas")
    print(f"Total de Jogos Jogados: {total_jogos}")
    
    if total_jogos > 0:
        perc_vit_total = (total_vitorias / total_jogos) * 100
        perc_der_total = (total_derrotas / total_jogos) * 100
        print(f"Percentual de Vitórias Geral: {perc_vit_total:.2f}%")
        print(f"Percentual de Derrotas Geral: {perc_der_total:.2f}%")
    else:
        print("Nenhum jogo jogado por nenhum jogador ainda.")

def home():
    nome_jogador_atual = None

    while True:
        if nome_jogador_atual:
            print(f"\nJogador atual: {nome_jogador_atual} | Saldo: {todos_os_jogadores[nome_jogador_atual]['saldo']} fichas")
        else:
            print("\nNenhum jogador selecionado. Por favor, configure um usuário.")
        
        mostrar_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            if nome_jogador_atual:
                jogar_roleta(nome_jogador_atual)
            else:
                print("Por favor, configure um usuário antes de jogar.")
        elif opcao == "2":
            print("\nDeseja ver as estatísticas do seu perfil ou de todos os jogadores?")
            print("1. Meu Perfil")
            print("2. Todos os Jogadores")
            escolha_estatisticas = input("Opção: ").strip()
            
            if escolha_estatisticas == "1":
                if nome_jogador_atual:
                    mostrar_estatisticas_jogador(nome_jogador_atual)
                else:
                    print("Nenhum jogador selecionado para ver o perfil.")
            elif escolha_estatisticas == "2":
                mostrar_todos_estatisticas()
            else:
                print("Opção inválida.")
        elif opcao == "3":
            nome_jogador_atual = configurar_utilizador()
        elif opcao == "4":
            print("Saindo do jogo. Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    home()