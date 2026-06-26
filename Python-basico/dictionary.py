precos = [1500,1000,800,2000]
produtos = ['celular', 'camera', 'fone de ouvido', 'monitor']

# dic_precos = {
#     'celular': 1500,
#     'camera': 1000, 
#     'fone de ouvido': 800,
#     'monitor': 2000
# }

# pegar item 
# preco_celular = dic_precos['celular']
# print(preco_celular)
# dic_precos['celular'] = 2000
# print(dic_precos)
# dic_precos['iphone'] = 4500
# print(dic_precos)

# dic_precos.pop('iphone')
# print(dic_precos)

# # tamanho 
# print(len(dic_precos))

# print('televisao' in dic_precos)
# print(dic_precos.keys())
# print(dic_precos.values())
# print('televisao' in dic_precos.keys())
# print(2000 in dic_precos.values())


# execicio
# sistema de consulta de preço


dic_precos = {
    'celular': 1500,
    'camera': 1000, 
    'fone de ouvido': 800,
    'monitor': 2000
}


# minha versao 
# produto_procurado = input('Digite o nome do Produto:')
# produto_procurado = produto_procurado.lower()

# if not produto_procurado in dic_precos:
#    print('Produto não encontrado!')
# else:
#    print(f'Nome do Produto: {produto_procurado}, Preco {dic_precos[produto_procurado]}')

produto_procurado = input('Digite o nome do Produto:')
produto_procurado = produto_procurado.lower()

if produto_procurado in dic_precos:
    preco = dic_precos[produto_procurado]
    print(f'Produto encontrado: {produto_procurado}, Preco {preco}')
else:
    print('Produto não encontrado, tente novamente!')