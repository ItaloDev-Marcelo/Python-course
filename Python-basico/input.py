nome = input('Digite seu nome: ')
email = input('Digite aqui seu email: ')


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
