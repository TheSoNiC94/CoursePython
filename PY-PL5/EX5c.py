#Agenda de reuniões (tupulos)- considera um tuplo com os horários marcados: agenda = ("09:00", "11:00", "15:00") 
#Mostra todos os horários; 
#Permite verificar se um horário existe; 
#Permite alterar um horário (convertendo); 
#Permite cancelar um horário (remover). 

agenda = ("09:00", "11:00", "15:00")
manha, meiomanha, tarde = agenda

print("Agenda de reuniões:", agenda)

#Permite verificar se um horário existe; 
verificar = input("Digite um horário para verificar se existe na agenda: ")
if verificar in agenda:
    print(f"O horário {verificar} existe na agenda.")
else:
    print("O horário não existe na agenda.")

#Permite alterar um horário (convertendo); 
if input("Deseja alterar um horário? (s/n): ") == 's':
    alterar = input("Digite o horário que deseja alterar: ")
    if alterar in agenda:
        agenda_lista = list(agenda)  # Convertendo para lista para permitir alteração
        novo_horario = input("Digite o novo horário: ")
        if novo_horario not in agenda:
            idx = agenda_lista.index(alterar)
            agenda_lista[idx] = novo_horario
            agenda = tuple(agenda_lista)  # Convertendo de volta para tupla
            print("Horário alterado com sucesso.")
            print("Agenda atualizada:", agenda)
    else:
        print("O horário que você deseja alterar não existe na agenda.")

#Permite cancelar um horário (remover). 
if input("Deseja cancelar um horário? (s/n): ") == 's':
    cancelar = input("Digite o horário que deseja cancelar: ")
    if cancelar in agenda:
        agenda = tuple(h for h in agenda if h != cancelar)
        print("Horário cancelado. Agenda atualizada:", agenda)
    else:
        print("O horário que você deseja cancelar não existe na agenda.")
    