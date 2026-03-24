LIMTE = 100
def verificar_limite(valor):
    resultado = "ok"
    if valor > LIMTE:
        resultado = "Valor ultrapassou o limite"
    return resultado

avaliacao = verificar_limite(150)
print(f"O resultado da avaliação foi: {avaliacao}")