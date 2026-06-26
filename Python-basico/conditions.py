# faturamento = 1000
# custo = 800

# lucro = faturamento - custo

# print(lucro)

# if lucro > 0:
#     print('Lucro:',lucro)
# else:
#     print('Prejuizo')
#     print(lucro)    
    
    

# produtos = ['iphone', 'ipad', 'airpod']
# novo_produto = input('Digite um novo produto:')
# novo_produto = novo_produto.lower()

# if novo_produto in produtos:
#     print('Produto ja cadastrado')
# else: 
#     print('Produto cadastrado com successo')
#     produtos.append(novo_produto)
    
# print(produtos)        
    
    
       

# acima de 15000 -> 500 bonus 
# acima de 10000 -> 150 de bonus
# acima de 50000 -> 50 de bonus 

vendas = 10000

# if vendas > 15000:
#      bonus = 500
# elif vendas > 10000:
#     bonus = 150
# elif vendas > 15000:
#      bonus = 50        
# else: 
#      bonus = 0 

# if vendas > 5000:
#      if vendas > 10000:
#          if vendas > 15000:
#              bonus = 500
#          else: 
#              bonus = 150    
#      else:
#          bonus = 50
# else:
#      bonus = 0             
 
# print("Bonus", bonus)         




# acima de 15000 -> 500 bonus 
# acima de 10000 -> 150 de bonus
# acima de 50000 -> 50 de bonus 
# vendas da empresa > 50000

# and = e or = ou
# vendas = 11000
# vendas_empresa = 40000
# meta_empresa = 50000

# if not vendas_empresa > meta_empresa:
#     bonus = 0
# else:
#   if vendas > 15000 and vendas_empresa > meta_empresa:
#      bonus = 500
#   elif vendas > 10000 and vendas_empresa > meta_empresa:
#     bonus = 150
#   elif vendas > 15000 and vendas_empresa > meta_empresa:
#      bonus = 50        
#   else: 
#      bonus = 0 
     
# print('Bonus', bonus)


# execicio desafio 
# lista input condição
# sistema de consulta de preço
precos = [1500,1000,800,2000]
produtos = ['celular', 'camera', 'fone de ouvido', 'monitor']
procurando_produto = input('Insira o nome do produto:')
procurando_produto = procurando_produto.lower()

if procurando_produto in produtos:
    index_produto = produtos.index(procurando_produto)
    print(f'Produto {procurando_produto} foi encontrado preço R$:{precos[index_produto]}')   
else:
    print('Produto não cadastrado!')
    
    
# versão do professor 

# produto_procurado = input('Digite um produto:')
# produto_procurado = produto_procurado.lower()

# if produto_procurado in produtos:
#      posicao = produtos.index(produto_procurado)
#      preco = precos[posicao]
#      print(f'Produto: {produto_procurado}, Preço: {preco}')
# else:
#     print('Produto não encontrado, tente novamente')