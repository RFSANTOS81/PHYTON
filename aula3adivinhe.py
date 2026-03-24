numero_secreto = int(8)

print("Tente adivinhar o numero entre 1 e 10.")

while True:
    try:
        palpite = int(input("Digite seu palpite: "))

        if palpite < numero_secreto:
            print("O número é maior.")
        elif palpite > numero_secreto:
            print("O número é menor.")
        else:
            print("Parabéns! Você acertou")
            break
    except ValueError:
        print("Por favor, digite um número inteiro entre 1 e 10.")
