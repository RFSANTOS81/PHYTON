notas = [8.5, 7.0, 9.0, 6.5, 8.0]
media = sum(notas) / len(notas)
print(f"A média das notas é: {media:.2f}")
for nota in notas:
    if nota >= 7.0:
        print(f"A nota {nota} Aprovado.")
    else:
        print(f"A nota {nota} Reprovado.")