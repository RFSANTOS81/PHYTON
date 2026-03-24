LIMITE_SEGURANCA = 80
lista_temp = [75, 82, 78, 90, 65, 100, 150, 200, 60]

def verificar_sensores(lista_temp):
    for temp in lista_temp:
        if temp > LIMITE_SEGURANCA:
            print(f"Alerta: Temperatura {temp} excede o limite de segurança!")

verificar_sensores(lista_temp)