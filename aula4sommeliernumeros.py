numeros = [20, 10, 5, 15, 7, 50, 6, 3, 8, 12]
for numero in numeros:
    if numero % 2 == 0 and numero > 10:
        print(f"O número {numero} é par e maior que 10.")
    else:
        print(f"O número {numero} não atende aos critérios.")