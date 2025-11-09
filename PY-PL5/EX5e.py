#Catálogo de livros - Guarda livros com o título como chave e o autor como valor.  
 #O programa deve: 
    #Permitir inserir novos livros; 
    #Mostrar todos; 
    #Atualizar um autor; 
    #Remover um livro. 

titulo = ""
autor = ""
catalogo = {}
while True:
    if input("Deseja inserir novo livro? (s/n): ") == 's':
        titulo = input("Digite o título do livro: ")
        autor = input("Digite o autor do livro: ")
        catalogo[titulo] = autor
    else:
        break

print("Catálogo de livros:", catalogo)

if input("Deseja Atualizar um autor? (s/n): ") == 's':
    titulo_atualizar = input("Digite o título do livro que deseja atualizar: ")
    if titulo_atualizar in catalogo:
        novo_autor = input("Digite o novo autor: ")
        catalogo[titulo_atualizar] = novo_autor
        print(f"Autor do livro '{titulo_atualizar}' atualizado para {novo_autor}.")
    else:
        print(f"O livro '{titulo_atualizar}' não está no catálogo.")
print("Catálogo atualizado:", catalogo)

if input("Deseja remover um livro? (s/n): ") == 's':
    titulo_remover = input("Digite o título do livro que deseja remover: ")
    if titulo_remover in catalogo:
        del catalogo[titulo_remover]
        print(f"Livro '{titulo_remover}' removido com sucesso.")
    else:
        print(f"O livro '{titulo_remover}' não está no catálogo.")
print("Catálogo atualizado:", catalogo)