import random # Para gerar o Resultado aleatório
import time # Para criar uma pausa e dar a ilusão de estar a aguardar o resultado
import sys # Para aceder a funcionalidades "write" escrever diretamente para o terminal, controlar o cursor e mostrar os símbolos sem adicionar novas linhas

# Dicionário global para armazenar estatísticas de todos os jogadores
todos_os_jogadores = {}

def animar_roleta():
    simbolos = ['|', '/', '-', '\\']
    print("A roleta está a rodar: ", end='', flush=True)
    for i in range(20):
        sys.stdout.write('\b' + simbolos[i % len(simbolos)])
        sys.stdout.flush()
        time.sleep(0.15)
    sys.stdout.write('\b \b')
    print()

def configurar_utilizador():
    nome = input("Digite seu nome: ")
    if nome not in todos_os_jogadores:
        todos_os_jogadores[nome] = {
            "jogos": 0,
            "vitorias": 0,
            "derrotas": 0,
            "resultadolist": []
        }
    return nome

def mostrar_menu():
    print("\n--- MENU ---")
    print("1. Jogar Roleta")
    print("2. Informação Estatística de todos os Jogadores")
    print("3. Configurar Utilizador")
    print("4. Sair")

def jogar_roleta(nome):
    stats = todos_os_jogadores[nome]
    print("\nEscolha sua aposta:")
    print("1. Cor (vermelho/preto)")
    print("2. Número (0-36)")
    print("3. Par/Ímpar")
    escolha = input("Opção: ")
    
    resultado = random.randint(0, 36)
    stats['resultadolist'].append(resultado)
    
    cores = {0: "verde"}
    for i in range(1, 37):
        if i % 2 == 0:
            cores[i] = "preto"
        else:
            cores[i] = "vermelho"

    if escolha == "1":
        while True:
            cor = input("Escolha a cor (vermelho/preto): ").lower()
            if cor in ["vermelho", "preto"]:
                break
            else:
                print("Cor inválida. Por favor, escolha 'vermelho' ou 'preto'.")
        animar_roleta()
        print(f"Resultado: {resultado} {cores[resultado]}")
        if cor == cores[resultado]:
            print("Você ganhou!")
            todos_os_jogadores[nome]['vitorias'] += 1
        else:
            print("Você perdeu!")
            todos_os_jogadores[nome]['derrotas'] += 1

    elif escolha == "2":
        while True:
            try:
                num = int(input("Escolha um número (0-36): "))
                if 0 <= num <= 36:
                    break
                else:
                    print("Número inválido. Digite entre 0 e 36.")
            except:
                print("Entrada inválida. Digite um número.")
        animar_roleta()
        print(f"Resultado: {resultado} {cores[resultado]}")
        if num == resultado:
            print("Você ganhou!")
            todos_os_jogadores[nome]['vitorias'] += 1
        else:
            print("Você perdeu!")
            todos_os_jogadores[nome]['derrotas'] += 1

    elif escolha == "3":
        while True:
            par_impar = input("Escolha (par/impar): ").lower()
            if par_impar in ["par", "impar"]:
                break
            else:
                print("Escolha inválida. Por favor, escolha 'par' ou 'impar'.")
        animar_roleta()
        print(f"Resultado: {resultado} {cores[resultado]}")
        if resultado == 0:
            print("Zero não conta como par ou ímpar. Você perdeu!")
            todos_os_jogadores[nome]['derrotas'] += 1
        elif (resultado % 2 == 0 and par_impar == "par") or (resultado % 2 == 1 and par_impar == "impar"):
            print("Você ganhou!")
            todos_os_jogadores[nome]['vitorias'] += 1
        else:
            print("Você perdeu!")
            todos_os_jogadores[nome]['derrotas'] += 1
    else:
        print("Opção inválida.")

    todos_os_jogadores[nome]['jogos'] += 1

def mostrar_estatisticas(nome):
    stats = todos_os_jogadores[nome]
    print(f"\n--- Estatísticas de {nome} ---")
    print(f"Jogos jogados: {stats['jogos']}")
    print(f"Vitórias: {stats['vitorias']}")
    print(f"Derrotas: {stats['derrotas']}")
    print(f"Números sorteados: {stats['resultadolist']}")

def mostrar_todos_estatisticas():
    print("\n--- Estatísticas de Todos os Jogadores ---")
    total_jogos = 0
    total_vitorias = 0
    total_derrotas = 0
    # Para porcentagens de números sorteados
    freq_numeros = {i:0 for i in range(37)}  # inicializa contagem de cada número
    total_resultados = 0

    for jogador, stats in todos_os_jogadores.items():
        jogos = stats['jogos']
        vitorias = stats['vitorias']
        derrotas = stats['derrotas']
        total_jogos += jogos
        total_vitorias += vitorias
        total_derrotas += derrotas

        # Contar frequência de números
        for num in stats['resultadolist']:
            freq_numeros[num] += 1
            total_resultados += 1

        print(f"\nJogador: {jogador}")
        print(f"Jogos jogados: {jogos}")
        print(f"Vitórias: {vitorias}")
        print(f"Derrotas: {derrotas}")
        # Percentual de vitórias e derrotas
        if jogos > 0:
            perc_vit = (vitorias / jogos) * 100
            perc_der = (derrotas / jogos) * 100
            print(f"Percentual de Vitórias: {perc_vit:.2f}%")
            print(f"Percentual de Derrotas: {perc_der:.2f}%")
        else:
            print("Sem jogos jogados ainda.")

    # Calculando porcentagem de cada número sorteado
    print("\n--- Percentuais de Números Sorteados ---")
    if total_resultados > 0:
        for num in range(37):
            perc = (freq_numeros[num] / total_resultados) * 100
            print(f"Número {num}: {perc:.2f}%")
    else:
        print("Ainda não há resultados sorteados.")

    # Percentual geral de vitórias e derrotas de todos os jogadores
    total_jogos = max(total_jogos, 1)  # evitar divisão por zero
    total_vit = max(total_vitorias, 0)
    total_der = max(total_derrotas, 1)
    perc_vit_total = (total_vit / total_jogos) * 100
    perc_der_total = (total_der / total_jogos) * 100
    print("\n--- Percentuais Gerais ---")
    print(f"Percentual de vitórias de todos os jogadores: {perc_vit_total:.2f}%")
    print(f"Percentual de derrotas de todos os jogadores: {perc_der_total:.2f}%")

def home():
    nome = configurar_utilizador()
    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            jogar_roleta(nome)
        elif opcao == "2":
            # Aqui pode-se escolher mostrar estatísticas do usuário ou de todos
            print("\nDeseja ver as estatísticas do seu jogador ou de todos?")
            print("1. Meu Perfil")
            print("2. Todos")
            escolha = input("Opção: ")
            if escolha == "1":
                mostrar_estatisticas(nome)
            elif escolha == "2":
                mostrar_todos_estatisticas()
            else:
                print("Opção inválida.")
        elif opcao == "3":
            nome = configurar_utilizador()
        elif opcao == "4":
            # Mostrar estatísticas finais de todos
            mostrar_todos_estatisticas()
            print("Saindo do jogo. Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")
home()