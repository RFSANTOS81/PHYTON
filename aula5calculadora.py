META_VENDAS = 10000
PERCENTUAL_BONUS = 0.10
lista_vendedores = ["João", "Maria", "Carlos", "Ana", "Pedro"]
lista_vendas = [5000.00, 12000.00, 8000.00, 15000.00, 7000.00]

def calcular_bonus(valor_vendido):
    if valor_vendido >= META_VENDAS:
        bonus = valor_vendido * PERCENTUAL_BONUS
    else:
        bonus = 0
    return bonus
for i, venda in enumerate(lista_vendas):
    bonus = calcular_bonus(venda)
    print(f"Vendedor: {lista_vendedores[i]}, Valor Vendido: R${venda:.2f}, Bônus: R${bonus:.2f}")
