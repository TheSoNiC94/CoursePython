import random # Para gerar o Resultado aleatório
import time # Para criar uma pausa e dar a ilusão de estar a aguardar o resultado
import sys # Para aceder a funcuionalidades "write" escrever diretamente para o terminal,controlar o cursor e mostrar os símbolos sem adicionar novas linhas

def animar_roleta():
    simbolos = ['|', '/', '-', '\\'] # Uma lista com os caracteres para criar a animação
    print("A roleta está a rodar: ", end='', flush=True) # O flush foi posto para garantir o tempo em que os simbolos vao ser apresentados
    for i in range(20): # Para defenir a duração da "animação", alterar o range altera a duração
        sys.stdout.write('\b' + simbolos[i % len(simbolos)]) # Para imprimir os simbolos especificar que os simbolos é que vao ser apagados e nao a frase
        sys.stdout.flush() # Novamente para garantir a que sejam rapidamente escritos os simbolos para ser mais suave a animação
        time.sleep(0.15) # Aqui define a velocidade da animação, aumentar o valor abranda a animação e diminuir o valor acelera-a
    sys.stdout.write('\b \b') # para apagar o ultimo simbolo da animação apos o "for" terminar, substituindo por espaço e voltando o cursor
    print() # Para imprimir a proxima informação numa nova linha (contrariando o "end" do "print anterior")

resultadolist = []
todos_os_jogadores = {}

def configurar_utilizador(): # Função para introduzir o nome do utilizador
    nome = input("Digite seu nome: ")
    # Se o nome não estiver no dicionário, inicialize
    if nome not in todos_os_jogadores:
        todos_os_jogadores[nome] = {"jogos": 0, "vitorias": 0, "derrotas": 0}
    return nome

def mostrar_menu(): # Função com o menu, para que seja exibido apos cada jogada
    print("\n--- MENU ---")
    print("1. Jogar Roleta")
    print("2. Informação Estatística da Sessão")
    print("3. Configurar Utilizador")
    print("4. Sair")

def jogar_roleta(stats): # Função que vai fazer a seleção da tipo de aposta
    print("\nEscolha sua aposta:")
    print("1. Cor (vermelho/preto)")
    print("2. Número (0-36)")
    print("3. Par/Ímpar")
    escolha = input("Opção: ")
    
    resultado = random.randint(0, 36) # Numero aleatorio inteiro de 0 a 36
    resultadolist.append(resultado)
    cores = {0: "verde"}
    for i in range(1, 37): # Cria um dicionário "cores" onde cada número de 0 a 36 está associado à sua cor correspondente
        if i % 2 == 0: # Se o número for par atribui a cor preto a esse número.
            cores[i] = "preto"
        else: # Se o número for impar atribui a cor vermelho a esse número.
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
            stats["vitorias"] += 1
        else:
            print("Você perdeu!")
            stats["derrotas"] += 1

    elif escolha == "2":
        num = int(input("Escolha um número (0-36): "))
        animar_roleta()
        print(f"Resultado: {resultado} {cores[resultado]}")
        if num == resultado:
            print("Você ganhou!")
            stats["vitorias"] += 1
        else:
            print("Você perdeu!")
            stats["derrotas"] += 1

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
            stats["derrotas"] += 1
        elif (resultado % 2 == 0 and par_impar == "par") or (resultado % 2 == 1 and par_impar == "impar"):
            print("Você ganhou!")
            stats["vitorias"] += 1
        else:
            print("Você perdeu!")
            stats["derrotas"] += 1
    else:
        print("Opção inválida.")

    stats["jogos"] += 1  # Aumenta o contador de jogos feitos
    
def mostrar_estatisticas(nome):
    # Mostrar estatísticas de todos os jogadores
    print("\n--- Estatísticas de todos os jogadores ---")
    for jogador, stats in todos_os_jogadores.items():
        print(f"\nJogador: {jogador}")
        print(f"Jogos jogados: {stats['jogos']}")
        print(f"Vitórias: {stats['vitorias']}")
        print(f"Derrotas: {stats['derrotas']}")
        print(f"numeros sorteados:\n {resultadolist}")

def mostrar_estatisticas_jogador(nome):
    # Mostrar estatísticas do jogador atual
    stats = todos_os_jogadores[nome]
    print(f"\n--- Estatísticas de {nome} ---")
    print(f"Jogos jogados: {stats['jogos']}")
    print(f"Vitórias: {stats['vitorias']}")
    print(f"Derrotas: {stats['derrotas']}")
    print(f"numeros sorteados:\n {resultadolist}")
    
def home():
    nome = configurar_utilizador()
    stats = {"jogos": 0, "vitorias": 0, "derrotas": 0}

    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            jogar_roleta(stats)
        elif opcao == "2":
            mostrar_estatisticas(stats, nome)
        elif opcao == "3":
            nome = configurar_utilizador()
        elif opcao == "4":
            mostrar_estatisticas(stats, nome)
            print("Saindo do jogo. Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")
home()