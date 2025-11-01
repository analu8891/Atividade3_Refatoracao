def calcular_imc(peso, altura):
    return peso / (altura ** 2)

def classificar_imc(imc):
    if imc < 18.5:
            return "Abaixo do peso"
    elif imc < 25:
        return "Peso normal"
    elif imc < 30:
        return "Sobrepeso"
    elif imc < 35:
        return "Obesidade grau I"
    elif imc < 40:
        return "Obesidade grau II"
    else:
        return "Obesidade grau III"
    

def main():
    print("Programa para calcular o IMC de uma pessoa.")
    nome = input("Digite o nome: ")
    peso = float(input("Digite o peso (kg): "))
    altura = float(input("Digite a altura (m): "))

    imc = calcular_imc(peso, altura)
    print(f"O IMC de {nome} é {imc:.2f}")

    classificacao = classificar_imc(imc)
    print(f"Classificação: {classificacao}")


if __name__ == "__main__":
    main()