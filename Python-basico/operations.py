faturamento = 1000
custo = 700

novas_vendas = 300


faturamento = faturamento + novas_vendas # somar
imposto = faturamento * 0.1 # multplicação
lucro = faturamento - custo - imposto # subtrair
print(faturamento)
print(lucro)
margem_lucro = lucro / faturamento  # divider
print(margem_lucro)

# restituicao = imposto * 0.1
# print(restituicao)
# restituicao = faturamento ** 0.1 # ** potencia
# print(restituicao)

# Mod resto da divisão
# retorna o resta da divisao
# 10 % 3 
print(10 % 3)
tempo_em_meses = 160
tempo_em_anos = int(tempo_em_meses / 12)
print(tempo_em_anos, 'anos')
print(tempo_em_meses % 12, 'meses')

numero = 123.37
print(round(numero))


faturamento = 123_442_565 #edicao visual para facilitar 