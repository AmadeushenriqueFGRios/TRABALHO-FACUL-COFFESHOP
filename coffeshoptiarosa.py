class Produto:
   def __init__(self, nome, preco, ingredientes):
     self.nome = nome
     self.preco = preco
     self.ingredientes = ingredientes

   def  __repr__(self):
      return f"Produto:{self.nome}\nPreço:{self.preco:.2f}\nIngredientes:{self.ingredientes}"

class Cliente:
    def __init__(self, nome, email, telefone, endereco):
     self.nome = nome
     self.email = email
     self.telefone = telefone
     self.endereco = endereco

    def  __repr__(self):
     return f"Nome:{self.nome}\nEmail:{self.email}\nTelefone:{self.telefone}\nEndereço:{self.endereco}"

class Pedido:
   def __init__(self, cliente, produtos):
    self.cliente = cliente
    self.produtos = produtos
    self.valor_total = sum([item['produto'].preco * item['quantidade'] for item in produtos])

   def __repr__(self):
        produtos_str = ', '.join([f"{item['produto'].nome} (x{item['quantidade']})" for item in self.produtos])
        return f"Pedido(cliente={self.cliente.nome}, produtos=[{produtos_str}], valor_total={self.valor_total:.2f})"


# criando Produtos do Coffe Shop Tia Rosa

produto1 = Produto("Café Expresso", 5.00, ["café", "água", "café feito na maquina forte e mais amargo"   ])
produto2 = Produto("Café Italiano", 6.00, ["café", "água","Feito na cafeteira italiana"])
produto3 = Produto("Cappuccino", 7.00, ["1/3 de café expresso", "1/3 de leite", "1/3 de espuma de leite"])
produto4 = Produto("Café com Leite", 5.00, ["1/2 de café", "1/2 de leite "])
produto5 = Produto("Sanduiche natural", 7.00, ["pão de forma integral", "peito de peru defumado", "queijo", "patê de azeitona"])
produto6 = Produto("Duzia de pão de queijo", 12.00,  [" 12 pães de queijo", "300 gramas", "queijo de minas", "povilho", "leite","ovo","manteiga"])
produto7 = Produto("Pão de queijo grande", 5.00, ["1 pão de queijo","80 gramas", "queijo de minas", "povilho", "leite","ovo","manteiga"])

#Recepcniona o cliente
print("Bem vindo ao  Coffe Shop Tia Rosa")

fazer_pedido = input("Gostaria de fazer um pedido? Digite S de sim ou N de não: ").upper()

if fazer_pedido == 'S':
    # Criando o menu
    menu = [produto1, produto2, produto3, produto4, produto5, produto6, produto7]

    # exibindo o menu com os produtos numerados
    print("\n### Menu de Produtos ###")
    for i, produto in enumerate(menu):
      print(f"{i + 1}. {produto.nome} - R${produto.preco:.2f}  \n   Ingredientes: {produto.ingredientes}")

    # icicia a lista de peidos
    produtos_do_pedido = []

    # Para fazer o pedido em loop ate o cleinte finalizar as escolhas
    while True:
        escolhendo_produto_input = input("Escolha um produto pelo numero (ou digite 9 para finalizar): ")
        if escolhendo_produto_input == '9':
            break

        try:
            escolhendo_produto_index = int(escolhendo_produto_input) - 1
            if 0 <= escolhendo_produto_index < len(menu):
                produto_escolhido = menu[escolhendo_produto_index]

                # pedi a quantidade do iten
                while True:
                     try:
                        quantidade_input = int(input(f"Quantos {produto_escolhido.nome} você gostaria? "))
                        if quantidade_input > 0:
                            produtos_do_pedido.append({'produto': produto_escolhido, 'quantidade': quantidade_input})
                            print(f"{quantidade_input} x {produto_escolhido.nome} adicionado(s) ao pedido.")
                            break 
                     except ValueError:
                        print("Por favor, digite um número inteiro válido para a quantidade.")
        except ValueError:
            print("Por favor, digite um número válido para o produto.")

    # mostra o pedido que foi feito pepara o cliente revisar
    if produtos_do_pedido:
        while True:
            print("\n### Seu Pedido Atual ###")
            current_total = 0
            for i, item in enumerate(produtos_do_pedido):
                produto = item['produto']
                quantidade = item['quantidade']
                print(f"{i+1}. {produto.nome}: Quantidade {quantidade} - R${produto.preco * quantidade:.2f}")
                current_total += produto.preco * quantidade
            print(f"Valor Total Atual: R${current_total:.2f}")

            
            if not produtos_do_pedido:
                print("\nSeu pedido está vazio. Pedido cancelado.")
                break # Exit modification loop if order is empty

           
            modificar_pedido = input("Deseja remover (R), modificar quantidade (M), ou finalizar (F) o pedido? ").upper()

            # Remove um itam do peido
            if modificar_pedido == 'R':
                while True:
                    item_remover_input = input("Digite o número do item que deseja remover (ou digite 0 para cancelar): ")
                    try:
                        item_remover_index = int(item_remover_input) - 1
                        if item_remover_index == -1:
                            print("Remoção cancelada.")
                            break
                        elif 0 <= item_remover_index < len(produtos_do_pedido):
                            removed_item = produtos_do_pedido.pop(item_remover_index)
                            print(f"{removed_item['produto'].nome} removido do pedido.")
                            break 
                        else:
                            print("Número de item inválido. Por favor, digite um número da lista.")
                    except ValueError:
                        print("Entrada inválida. Por favor, digite o número do item.")

           #Moodifica quantidade do item
            elif modificar_pedido == 'M':
                while True:
                    item_modificar_input = input("Digite o número do item que deseja modificar (ou digite 0 para cancelar): ")
                    try:
                        item_modificar_index = int(item_modificar_input) - 1
                        if item_modificar_index == -1: 
                            print("Modificação cancelada.")
                            break
                        elif 0 <= item_modificar_index < len(produtos_do_pedido):
                            while True:
                                try:
                                    nova_quantidade_input = int(input(f"Digite a nova quantidade para {produtos_do_pedido[item_modificar_index]['produto'].nome}: "))
                                    if nova_quantidade_input > 0:
                                        produtos_do_pedido[item_modificar_index]['quantidade'] = nova_quantidade_input
                                        print(f"Quantidade de {produtos_do_pedido[item_modificar_index]['produto'].nome} atualizada para {nova_quantidade_input}.")
                                        break 
                                    else:
                                        print("A quantidade deve ser maior que zero.")
                                except ValueError:
                                    print("Entrada inválida para a quantidade. Por favor, digite um número inteiro.")
                            break 
                        else:
                            print("Número de item inválido. Por favor, digite um número da lista.")
                    except ValueError:
                        print("Entrada inválida. Por favor, digite o número do item.")

            elif modificar_pedido == 'F':
                print("Finalizando pedido...")
                break 


        # depois do pedido o cadastro do cliente
        if produtos_do_pedido:
            print("\nPor favor, informe seus dados:")
            nome_cliente = input("Qual o seu nome? ")
            email_cliente = input("Qual o seu email? ")
            telefone_cliente = input("Qual o seu telefone? ")
            endereco_cliente = input("Qual o seu endereço? ")

            cliente1 = Cliente(nome_cliente, email_cliente, telefone_cliente, endereco_cliente)

            # cria a ordem do peido 
            pedido1 = Pedido(cliente1, produtos_do_pedido)

            # mostra o peido finalizado
            print("\n### Resumo do Pedido ###")
            print(pedido1)
        else:
            print("Pedido cancelado.")


    else:
        print("Nenhum produto selecionado. Pedido cancelado.")

else:
    print("Obrigado por visitar o Coffe Shop Tia Rosa!")