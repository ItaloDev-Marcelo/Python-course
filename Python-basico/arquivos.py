# arquivo = open('vendas.txt', 'r')
# w = escrita
# r = leitura

# fazer o que quiser com o arquivo 
# arquivo.close()

with open('vendas.txt', 'r') as arquivo:
    #  fazer o que quiser com o arquivo 
    # infos = arquivo.read() abrir do jeito que esta no arquivo.txt
    infos = arquivo.readlines() # separa tudo como uma lista
    
vendas_total = 0
for item  in infos:
    item = item.replace('\n', '')
    item = item.replace(' ', '')
    resutado = item.split(',')
    valor = resutado[1]
    valor = float(valor)
    vendas_total = vendas_total + valor
    print(valor) 

print(vendas_total)    