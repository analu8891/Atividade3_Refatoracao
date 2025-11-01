from funcoes_imc import calcular_imc, classificar_imc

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