
lista_precos = [1500,1000,800,3000]

total_imposto = 0 # acumulado
print(total_imposto)

def calcular_imposto(preco,aliquata1 = 0.2, aliquata2 = 0.15, aliquata3 =0.1):
    if preco > 2000:
         imposto = preco * aliquata1
    elif preco > 1000:   
       imposto = preco * aliquata2
    else:   
       imposto = preco * aliquata3
       print(f"Preço: {preco}, Imposto: {imposto}") 
    return imposto   
    

for preco in lista_precos:
     imposto = calcular_imposto(preco, aliquata1=0.25) # keyword argument 
     imposto = calcular_imposto(preco, 0.25, 0.17, 0.4) # keyword argument # position argument
     total_imposto = total_imposto + imposto
print(total_imposto)

# def se_inscrever():
#     print('Se inscreva no canal')

# for i in range(10):
#     se_inscrever()


def calcular_imposto2(preco,ir=0.275,csll=0.035, iss=0.05):
    imposto_ir = preco * ir
    imposto_csll = preco * csll
    imposto_iss = preco * iss
    return imposto_ir,imposto_csll,imposto_iss

resposta = calcular_imposto2(1000)
print(resposta)
# (275.0, 35.0, 50.0)