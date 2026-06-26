# for i  in range(10): 
#     print('Se inscreva no canal')
#     print('Já se inscreveu!')


lista_precos = [1500,1000,800,2000]
# imposto = 0.1

# for precos in lista_precos:
#      imposto = precos * 0.1
#      print(f"Preço: {precos}, Imposto: {imposto}")
     
# regra do imposto
# preco ate 1000 -> imposto e de 10%
# preco maior do que 1000 -> imposto e de 15%

# minha versao 

# for precos in lista_precos:
#     if precos > 1000:
#         imposto = precos * 0.15
#         print(f"Preço: {precos}, Imposto: {imposto}")
#     else:
#         imposto = precos * 0.1
#         print(f"Preço: {precos}, Imposto: {imposto}")

# versao do professor 

# for precos in lista_precos:
#      if precos > 1000:   
#        imposto = precos * 0.15
#      else:   
#        imposto = precos * 0.1
#      print(f"Preço: {precos}, Imposto: {imposto}")
     
     
# total de imposto 

# total_imposto = 0 # acumulado
# print(total_imposto)
# for precos in lista_precos:
#      if precos > 1000:   
#        imposto = precos * 0.15
#      else:   
#        imposto = precos * 0.1
#      print(f"Preço: {precos}, Imposto: {imposto}")
#      total_imposto = total_imposto + imposto
#      print(total_imposto)

# execicio desafio 
     
# com ajudar na internet     
     
# vendas_22 = {'jan': 1500, 'fev': 15500, 'mar':14000, 'abr': 16600, 'mai': 16300, 'jun': 17000}
# vendas_23 = {'jan': 17000, 'fev': 15000, 'mar':17500, 'abr': 16900, 'mai': 16000, 'jun': 18500}

# part 1 saber quanto variou percentualmente cada mes de 2023 em comparacao a 2022

# percentual_cada_mes = 0

# for mes in vendas_23:
#      venda_22 = vendas_22[mes]
#      venda_23 = vendas_23[mes]
#      percentual_cada_mes = venda_22 / venda_23 
#      print(f"Mes {mes}, vendas: {venda_23}, porcentual comprado com 2022: {percentual_cada_mes * 100:.2f}%")


# simule: se a empresa tivesse pelo menos empatado com 2022 nos meses que ela vendeu menos qual teria sido o faturamento

# vendas_22 = {'jan': 1500, 'fev': 15500, 'mar':14000, 'abr': 16600, 'mai': 16300, 'jun': 17000}
# vendas_23 = {'jan': 17000, 'fev': 15000, 'mar':17500, 'abr': 16900, 'mai': 16000, 'jun': 18500}
# total_acumulado_simulado = 0

# for mes in vendas_23:
#     venda_22 = vendas_22[mes]
#     venda_23 = vendas_23[mes]
#     if venda_23 < venda_22:
#       faturamento = venda_22
#       diferenca = venda_22 - venda_23
#       print(f'Mes: {mes} Vendeu menos! Diferença de {diferenca}, simulacao com 2022 : {faturamento}')
#     else:
#       faturamento = venda_23 
#       print(f'Mes {mes} |  Meta batida ou igual! Faturamento real mantido: R$ {faturamento}')
#       total_acumulado_simulado += faturamento
# print("-" * 50)
# print(f'Faturamento total simulado seria igual a {total_acumulado_simulado}')          
        
      
vendas_22 = {'jan': 1500, 'fev': 15500, 'mar':14000, 'abr': 16600, 'mai': 16300, 'jun': 17000}
vendas_23 = {'jan': 17000, 'fev': 15000, 'mar':17500, 'abr': 16900, 'mai': 16000, 'jun': 18500}

# part 1 saber quanto variou percentualmente cada mes de 2023 em comparacao a 2022

for mes in vendas_23:
  valor_22 = vendas_22[mes]
  valor_23 = vendas_23[mes]
  var_percentual = valor_23 / valor_22 - 1
  print(f'Variação do {mes}: {var_percentual:.1%}')


# simule: se a empresa tivesse pelo menos empatado com 2022 nos meses que ela vendeu menos qual teria sido o faturamento

faturamento_total_simulado = 0
for mes in vendas_23:
  valor_22 = vendas_22[mes]
  valor_23 = vendas_23[mes]
  var_percentual = valor_23 / valor_22 - 1
  if valor_23 < valor_22:
    faturamento_total_simulado = faturamento_total_simulado + valor_22
  else:
    faturamento_total_simulado = faturamento_total_simulado + valor_23     
  # print(f'Variação do {mes}: {var_percentual:.1%}')
print(faturamento_total_simulado)



faturamento_total_simulado = 0
for mes in vendas_23:
  valor_22 = vendas_22[mes]
  valor_23 = vendas_23[mes]
  var_percentual = valor_23 / valor_22 - 1
  if valor_23 < valor_22:
    vendas_23[mes] = valor_22
    
faturamento_total = sum(vendas_23.values())
print(faturamento_total)

