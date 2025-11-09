#Gestor de carrinho de compras (listas) 
    #Pede produtos ao utilizador até ele escrever "fim". 
        #Depois: 
            #1. Mostra todos os produtos; 
            #2. Permite atualizar um produto; 
            #3. Permite remover um produto. 


carrinho = []
prod=0

#Pede produtos ao utilizador até ele escrever "fim".
while prod != "fim":
    prod=input("Introduza o nome do produto a adicionar a lista de compras (ou 'fim' para terminar): ")
    carrinho.append(prod)

#Mostra todos os produtos
    print("Lista de compras:", carrinho)

#Permite atualizar um produto
if input("Deseja atualizar um produto? (s/n): ") == 's':
    prodold = input("Introduza o nome do produto a atualizar: ")
    prodnew = input("Introduza o novo nome do produto: ")

    if prodold in carrinho:
        carrinho_index = carrinho.index(prodold)
        carrinho[carrinho_index] = prodnew
        print("Produto atualizado com sucesso.")
        print("Lista de compras atualizada:", carrinho)
    else:
        print("Produto não encontrado na lista.")


#Permite remover um produto
if input("Deseja remover um produto? (s/n): ") == 's':
    prodremov = input("Introduza o nome do produto a remover: ")
    if prodremov in carrinho:
        carrinho.remove(prodremov)
        print("Produto removido com sucesso.")
        print("Lista de compras atualizada:", carrinho)
    else:
        print("Produto não encontrado na lista.")
