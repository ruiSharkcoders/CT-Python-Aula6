anoNascimento = int(input("Em que ano nasceu o atleta: "))

idade = 2025-anoNascimento

if idade <= 9:
    print("O atleta está na base Mirim")
elif idade <= 14:
    print("O atleta está na base Infantil")
elif idade <= 19:
    print("O atleta está na base junior")
elif idade <= 25:
    print("O atleta está na base senior")
else:
    print("O atleta está na base master")