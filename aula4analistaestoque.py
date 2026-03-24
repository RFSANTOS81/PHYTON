estoque = ["teclado", "mouse", "monitor", "caixa de som"]
input_produto = input("Digite o nome do produto para verificar se está em estoque: ")
if input_produto in estoque:
    print(f"O produto '{input_produto}' está disponível.")
else:
    insert_produto = input(f"O produto '{input_produto}' não está em estoque. Deseja adicioná-lo? (s/n): ")
    if insert_produto.lower() == 's':
        estoque.append(input_produto)
        print(f"O produto '{input_produto}' foi adicionado ao estoque.")
    print("Estoque atualizado:", estoque)