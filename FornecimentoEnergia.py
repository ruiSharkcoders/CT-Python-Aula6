# Perguntar ao utilizador
consumo = float(input("Quantos kWh foram consumidos? "))
tipo = input("Tipo de instalação (R-Residencial, C-Comercial, I-Industrial): ").upper()

# Inicializar preço e aviso
preco = 0
aviso = ""

# Calcular preço e definir aviso
if tipo == "R":  # Residencial
    if consumo <= 500:
        preco = consumo * 0.40
        aviso = "Consumo normal"
    else:
        preco = consumo * 0.65
        aviso = "Consumo elevado"

elif tipo == "C":  # Comercial
    if consumo <= 1000:
        preco = consumo * 0.55
        aviso = "Consumo normal"
    else:
        preco = consumo * 0.60
        aviso = "Consumo elevado"

elif tipo == "I":  # Industrial
    if consumo <= 5000:
        preco = consumo * 0.55
        aviso = "Consumo normal"
    else:
        preco = consumo * 0.60
        aviso = "Consumo elevado"

else:
    print("Tipo de instalação inválido!")

# Mostrar resultado
if preco > 0:
    print(f"O preço a pagar é: {preco:.2f} €")
    print(f"Aviso: {aviso}")
