from datetime import date
name = input('Insira seu nome:')
age = int(input('Insira sua idade:'))

def current_year():
    return date.today().year


def whenYour100(age,nome):
    year = current_year()
    current_age = year - (year - age)
    result = 100 - current_age
    when_100 = year + result
    text = f"{nome} ainda tem {result} para chegar aos  100 anos, no ano de {when_100} tera 100 anos"
    return text

result = whenYour100(age,name)

print(result)
# Extra 
def howMayTimes(num,result):
    for _ in range(num):
      print(result)
        
how_many_times = int(input('Quantas vezes que repetir o resultado:'))
howMayTimes(how_many_times,result)