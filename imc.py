def calcular_imc(peso, altura):
    if altura > 3:  # converte cm para metros
        altura = altura / 100
    return peso / (altura ** 2)


def classificar_imc(imc):
    if imc < 18.5:
        return "Abaixo do peso"
    elif imc < 25:
        return "Peso normal"
    elif imc < 30:
        return "Sobrepeso"
    else:
        return "Obesidade"


def main():
    print("=== Calculadora de IMC ===")

    try:
        peso = float(input("Digite seu peso (kg): "))
        altura = float(input("Digite sua altura (m ou cm): "))

        if peso <= 0 or altura <= 0:
            print("Erro: valores devem ser positivos.")
            return

        imc = calcular_imc(peso, altura)

        print(f"\nSeu IMC é: {imc:.2f}")
        print(f"Classificação: {classificar_imc(imc)}")

    except ValueError:
        print("Erro: digite apenas números válidos.")


if __name__ == "__main__":
    main()