#Sistema de presenças- guarda os nomes dos alunos presentes numa aula. 
    #Garante que não há repetições; 
    #Permite verificar se um aluno esteve presente; 
    #Permite adicionar e remover alunos. 

presencas = set()
nome_aluno = 0

while nome_aluno != ("fim"):
    nome_aluno = input("Digite o nome do aluno presente (ou 'fim' para encerrar): ")
    presencas.add(nome_aluno)

presencas.discard("fim")  # Remove 'fim' se estiver na lista
print("Lista de presenças:", presencas)

if input("Deseja verificar alguma presença? (s/n): ") == 's':
    verificar = input("Digite o nome do aluno para verificar se esteve presente: ")
    if verificar in presencas:
        print(f"O aluno {verificar} esteve presente.")
    else:
        print(f"O aluno {verificar} não esteve presente.")

if input("Deseja adicionar um aluno? (s/n): ") == 's':
    adicionar = input("Digite o nome do aluno que deseja adicionar: ")
    if adicionar not in presencas:
        presencas.add(adicionar)
        print(f"Aluno {adicionar} adicionado com sucesso.")
        print("Lista de presenças atualizada:", presencas)
    else:
        print(f"O aluno {adicionar} já está presente na lista.")
if input("Deseja remover um aluno? (s/n): ") == 's':
    remover = input("Digite o nome do aluno que deseja remover: ")
    if remover in presencas:
        presencas.remove(remover)
        print(f"Aluno {remover} removido com sucesso.")
        print("Lista de presenças atualizada:", presencas)
    else:
        print(f"O aluno {remover} não está presente na lista.")
