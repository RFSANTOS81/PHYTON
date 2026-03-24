TAXA_DOLAR = 5.0
TAXA_EURO = 5.5
def converter(valor_reais, moeda):
    valor_convertido = valor_reais / TAXA_DOLAR
    if moeda == "EUR":
        valor_convertido = valor_reais / TAXA_EURO
    return valor_convertido

valor_convertido_usd = converter(25.00, "USD")
valor_convertido_eur = converter(25.00, "EUR")
print("Valor de conversão de 25.00 reais")
print("Valor convertido para USD: ", valor_convertido_usd)
print("Valor convertido para EUR: ", valor_convertido_eur)