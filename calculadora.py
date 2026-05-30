def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        raise ValueError("Nao e possivel dividir por zero")
    return a / b

def main():
    print("=== Calculadora ===")
    print("Operacoes: + - * /")

    operacao = input("Escolha a operacao: ").strip()
    a = float(input("Digite o primeiro numero: "))
    b = float(input("Digite o segundo numero: "))

    if operacao == "+":
        print(f"Resultado: {somar(a, b)}")
    elif operacao == "-":
        print(f"Resultado: {subtrair(a, b)}")
    elif operacao == "*":
        print(f"Resultado: {multiplicar(a, b)}")
    elif operacao == "/":
        print(f"Resultado: {dividir(a, b)}")
    else:
        print("Operacao invalida")

if __name__ == "__main__":
    main()
