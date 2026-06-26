nome = 'Jonh Smiths'
vendas = [100,50,130,80,120,200]  
        #  0   1  2   3  4
produtos = ['iphone', 'ipad', 'airpod']

print(vendas[0])

total_vendas = sum(vendas)
print(total_vendas)
quantidade = len(vendas)
print(quantidade)
valor_max = max(vendas)
valor_min = min(vendas)
print(valor_max, valor_min)

posicao = vendas.index(130)
print(posicao) 
# print(vendas[posicao])
print(vendas[2:])

produtos = ['iphone', 'ipad', 'airpod']

# produtos_usuario = input('Digite o nome de um produto: ')
# print(produtos_usuario in produtos)


print('iphone' in produtos) # retorna verdadeiro ou falso

# editar item 
precos = [4700,2000,3765]
novo_preco = precos[0] * 1.1
precos[0] = novo_preco
print(precos)

#adicionar item
produtos.append('macBook')
precos.append(100000)
print(produtos)
print(precos)

# remove item 
produtos.remove('macBook')
precos.pop(-1)
print(produtos)
print(precos)

# inserir um valor 
produtos.insert(1, 'airpod')
print(produtos)

# contar valores
print(produtos.count('airpod'))

# ordernar

precos.sort(reverse=True)
print(precos)


