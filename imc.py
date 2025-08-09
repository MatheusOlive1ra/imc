# Cálculo de Índice de Massa Corporal

# Entrada de dados
altura = float(input("Digite sua altura em metros (ex: 1.75): "))
peso = float(input("Digite seu peso em kg (ex: 70): "))

# Cálculo
imc = peso / (altura ** 2)

# Classificação
if imc < 18.5:
    classificacao = "Baixo peso"
elif 18.5 <= imc <= 24.9:
    classificacao = "Peso adequado"
elif 25 <= imc <= 29.9:
    classificacao = "Sobrepeso"
elif 30 <= imc <= 34.9:
    classificacao = "Obesidade grau I"
elif 35 <= imc <= 39.9:
    classificacao = "Obesidade grau II"
else:
    classificacao = "Obesidade grau III"

# Saída
print(f"Seu IMC é: {imc:.2f} - {classificacao}")

