#Passwords - Cria um programa que pede uma senha (texto) e: 
#   Verifica se tem pelo menos 8 caracteres; 
#   Substitui todos os espaços por _; 
#   Mostra apenas os 3 primeiros e os 3 últimos caracteres; 
#   Remove todos os números.

password = input("Introduza uma senha: ")

# Verifica se a senha tem pelo menos 8 caracteres
if len(password) < 8:
    print("A senha deve ter pelo menos 8 caracteres.")
else:
# Substitui todos os espaços por _
    password = password.replace(" ", "_")
    
# # Mostra apenas os 3 primeiros e os 3 últimos caracteres
    password = password[:3] + "* * *" + password[-3:]    
    print("Senha formatada:", password)

# Remove todos os números
    for num in password:
        if num.isdigit():
            password = password.replace(num, "")


    print("Senha formatada sem números:", password)
