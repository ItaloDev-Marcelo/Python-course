faturamento = 1000
custo = 700
lucro = faturamento - custo

# print(f"Faturamento: {faturamento}, Custo: {custo}, Lucro: {lucro}")

# print("Faturamento:" + str(faturamento) + ', Custo: ' +
# str(custo) + ", Lucro:" + str(lucro))

email = 'Marcos33@gmail.com'
        #  012345678
print(email.lower())
print(email.find('@')) # -1, se não encontrar o elemento. se encontrar: posição do elemento
print(email[8])
posicao = email.find('@')
# servido = email[8:]
# servidor = email[posicao:]
servidor = email[posicao+1:]
print(servidor)
nome_email  = email[:posicao]
print(nome_email)

# tamanho de um texto len()  ->length
tamanho = len(email)
print(tamanho)

# trocar pedaco do texto

email_trocado = email.replace('gmail.com', 'hotmail.com')
print(email_trocado)

nome = 'jonh smith'
print(nome.capitalize())
print(nome.title())

# especiais  - formatação numericas
# .2f . tem casa decimal 2 quantas casas decimais e f float 
# \n caractere especial = enter 
# margem = lucro /  faturamento
# print(f"Faturamento: R${faturamento:.2f},\n Custo: {custo},\n Lucro: {lucro}")
# print(f'Margem: {margem:.1%}')



# execicios

# v1

nome = 'Thomas jackson smith'
email = 'thomasjson@hotmail.com'

# # descobir servidor

# find_servidor = email.find('@')
# servidor_atual = email[find_servidor+1:]
# print('Servidor atual:', servidor_atual)

# # pegar o 1 nome do usuario
# find_space = nome.find(' ')
# primeiro_nome = nome[:find_space]
# print('Primeiro nome: ',primeiro_nome)


# # construir uma mensagem: Usuario primeiro_nome cadastrado com sucesso com email tal
# print(f'Usuario: {primeiro_nome} cadastrado com sucesso com email: {email}')

# # construa uma mensagem : enviamos um link de confirmação para o email j****@gmail.com
# print(f'Enviamos um link de confirmação para o email {primeiro_nome[0]}***{servidor_atual} ')


# v2
# descobir servidor
posicao = email.find('@')
servidor = email[posicao:]
print(servidor)

# pegar o 1 nome do usuario

posicao = nome.find(' ')
primeiro_nome = nome[:posicao]
print(primeiro_nome)
# print(nome[1:4])  como fazer o corte 

# construir uma mensagem: Usuario primeiro_nome cadastrado com sucesso com email tal

mensagem = f"Usuario {primeiro_nome} cadastrado com sucesso com o email: {email}"
print(mensagem)

# construa uma mensagem : enviamos um link de confirmação para o email j****@gmail.com
primeira_letra = nome[0]
mensagem2 = f'Enviamos um link de confirmação para o email {primeira_letra}***{servidor}'
print(mensagem2)
