faturamento = 1200 # numero inteiro -> int
custo = 770
novas_vendas = 300
faturamento = faturamento + novas_vendas


# numeros inteiros
# numeros decimais
taxa_imposto = 0.1 # 0.1 = 10% numero decimal  -> float
# textos
mensagem = 'Faturamento foi de '
# booleanos
teve_lucro = False # boolean verdadeiro ou falso 

imposto = taxa_imposto * faturamento


print('Faturamento', faturamento)
print('Custo', custo)
print('Lucro', faturamento - custo - imposto)
print(mensagem, faturamento)