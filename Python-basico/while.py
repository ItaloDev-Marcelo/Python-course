# contador = 0
# while contador < 10:
#     print('se Inscreva no canal')
#     contador = contador + 1

while True:
      produtos = ['iphone', 'ipad', 'airpod']
      novo_produto = input('Digite um novo produto:')
      novo_produto = novo_produto.lower()

      if 'sair' == novo_produto:
          break

      if novo_produto in produtos:
        print('Produto ja cadastrado')
      else: 
        print(f'Produto {novo_produto} cadastrado com successo')
        produtos.append(novo_produto)
        
        
print(produtos)      

  
