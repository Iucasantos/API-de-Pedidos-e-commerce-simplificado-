import os
import time
from sqlalchemy import func
from database import SessionLocal
from models import Clientes, Pedidos, Produtos, Item_pedido,Status

#======================================|Funções recorrentes para executar ações repetitivas|======================================
def clear_screen(): os.system('cls' if os.name == 'nt' else 'clear')

def get_product_by_name(db, product_name):
    return db.query(Produtos).filter(Produtos.nome == product_name).first()

def get_products(db):
    return db.query(Produtos).all()

def print_products(products):
    for product in products:
        print(f"{product.nome} - Preço: {product.preco} - Estoque: {product.estoque}")

def get_itens(db, pedido_id):
    return(db.query(Item_pedido).filter(Item_pedido.pedido_id == pedido_id).all())
            
def list_order(itens):
    for item in itens:
        print(f"{item.produto.nome} - Preço: {item.quantidade} - Estoque: {item.valor_total}")

def get_item_by_product_name(db, pedido_id, nome_produto):
    return (db.query(Item_pedido)
        .join(Produtos)
        .filter(Item_pedido.pedido_id == pedido_id,Produtos.nome == nome_produto)
        .first())

def read_int(unit=">> "):
    while True:
        try:
            valor = int(input(unit))
            if valor >= 0:
                return valor
            print("Digite um número positivo")
            time.sleep(2)
        except ValueError:
            print("Digite um número válido!")
            time.sleep(2)

def read_float(unit=">> "):
    while True:
        try:
            valor = float(input(unit))
            if valor > 0:
                return valor

            print("Digite um valor maior que zero!")
            time.sleep(2)

        except ValueError:
            print("Digite um valor numérico válido!")
            time.sleep(2)
#======================================|Início do esqueleto de navegação do terminal interativo|======================================#
#=|Cadastro de cliente|=#
def forms():
    clear_screen()
    db = SessionLocal()
    nome = input("Digite seu nome: ")
    email = input("Digite seu email: ")
    tele = input("Digite seu telefone: ")
    ender = input("Digite seu endereço: ")
    cliente = Clientes(
        nome = nome,
        email = email,
        telefone = tele,
        endereco = ender
    )
    db.add(cliente)
    db.commit()
    main(db,cliente)

#=|Menu Principal|=
def main(db,cliente):
    while True:
        clear_screen()
        print("=" * 60)
        print("1 Cadastrar/Editar produtos")
        print("2 Realizar Pedido")
        print("0 Sair")
        print("=" * 60)

        unit = read_int()

        if unit == 1:
            clear_screen()
            product_management(db)

        elif unit == 2:
            clear_screen()
            pedido = Pedidos(
                cliente_id=cliente.id,
                quantidade=0,
                valor_total=0,
                status=Status.ABERTO
            )
            
            db.add(pedido)
            db.commit()
            db.refresh(pedido)
            order(db,pedido,cliente)

        elif unit == 0:
            clear_screen()
            print("Encerrando...")
            time.sleep(1)
            clear_screen()
            db.close()
            exit()
        else:
            clear_screen()
            print("Opção inválida!")
            time.sleep(2)
#======================================|MAnejo de produtos|======================================#
#=|Menu do Manejo de Produtos|=#
def product_management(db):
    while True:
        clear_screen()
        print("Produtos disponíveis:\n")
        products = get_products(db)
        print_products(products)

        print("="*60)
        # é possivel adicionar um produto já existente, estou ciente do erro mas para uma aplicação de terminal não há 
        # necessidade de corrigir isso
        print("1 Adicionar novo produto")
        print("2 Editar ou excluir produto existente")
        print("3 Voltar para o menu principal")
        print("="*60+"\n")

        try:
            choice = read_int()
            if choice == 1:
                clear_screen()
                add_product(db)
            elif choice == 2:
                clear_screen()
                select_product(db)
            elif choice == 3:
                clear_screen()
                return
            else:
                print("Opção inválida!")
                time.sleep(2)
                continue
        except Exception as e:
            print(f"Erro: {e}")
            input("Pressione ENTER...")

#=|Adição de produtos|=#
def add_product(db):
    try:
        nome = input("Nome: ")
        preco = read_float("Preço: ")
        estoque = read_int("Estoque: ")
        descricao = input("Descrição: ")

        novo_produto = Produtos(
            nome=nome,
            preco=preco,
            estoque=estoque,
            descricao=descricao
        )

        db.add(novo_produto)
        db.commit()
        db.refresh(novo_produto)
        clear_screen()

        print("\nProduto cadastrado com sucesso!")
        print("="*60)
        print(f"Nome: {novo_produto.nome}")
        print(f"Preço: {novo_produto.preco:.2f}")
        print(f"Estoque: {novo_produto.estoque}")
        print(f"Descrição: {novo_produto.descricao}")
        print("="*60+"\n")
        input("\nPressione ENTER para continuar...")

    except Exception as e:
            print(f"Erro: {e}")
            input("Pressione ENTER...")

#=|Seleção do produto a ser editado|=#
def select_product(db):
    while True:
        clear_screen()
        products = get_products(db)
        print("Produtos disponíveis:\n")
        print_products(products)

        print("\nDigite o nome do produto.")
        print("Deixe vazio para voltar.")
        nome_produto = input(">> ").strip()

        if not nome_produto:
            return

        produto = get_product_by_name(db,nome_produto)

        if produto: 
            clear_screen()
            edit_or_delete_product(db, produto)
        else:
            clear_screen()
            print("Produto não encontrado!")
            time.sleep(2)

#=|Edição do produto escolhido|=#
def edit_or_delete_product(db, produto):
    while True:
        clear_screen()
        
        print("=" * 60)
        print(
            f"Produto: {produto.nome} - "
            f"Preço: {produto.preco:.2f} - "
            f"Estoque: {produto.estoque}"
        )
        print(f"Descrição: {produto.descricao}")
        print("=" * 60)

        print("1 Editar nome")
        print("2 Editar preço")
        print("3 Editar estoque")
        print("4 Editar descrição")
        print("5 Excluir produto")
        print("6 Voltar")

        reservado = (db.query(func.sum(Item_pedido.quantidade)).join(Pedidos).filter(
            Item_pedido.produto_id == produto.id,
            Pedidos.status == Status.ABERTO).scalar()) or 0
        try:
            unit = read_int()
            if unit == 1:
                clear_screen()
                produto.nome = input("Novo nome: ")
                db.commit()

            elif unit == 2:
                clear_screen()
                produto.preco = read_float("Novo preço: ")
                db.commit()

            elif unit == 3:
                clear_screen()
                novo_estoque = read_int("Novo estoque: ")
                if novo_estoque < reservado:
                    print(f"Não é possível definir estoque menor que {reservado}, pois existem pedidos abertos.")
                    time.sleep(2)
                elif novo_estoque >= reservado:
                    produto.estoque = novo_estoque
                    db.commit()

            elif unit == 4:
                clear_screen()
                produto.descricao = input("Nova descrição: ")
                db.commit()

            elif unit == 5:
                possui_pedido_aberto = (db.query(Item_pedido).join(Pedidos).filter(
                    Item_pedido.produto_id == produto.id,
                    Pedidos.status == Status.ABERTO).first())
                if possui_pedido_aberto:
                    print("Produto atualmente sendo usado em um pedido ATIVO, não podendo ser excluido")
                    time.sleep(2)
                else:
                    db.delete(produto)
                    db.commit()
                    clear_screen()
                    print("Produto excluído!")
                    time.sleep(2)
                    return

            elif unit == 6:
                clear_screen()
                return
            
        finally:
            pass

#======================================|Realização de pedido|======================================#
#=|Menu de Criação do pedido|=#
def order(db,pedido,cliente):
    while True:
        clear_screen()
        print(' Seu pedido:')
        itens = get_itens(db, pedido.id)
        list_order(itens)
        total_valor = 0
        for item in itens:
            total_valor += item.valor_total
        pedido.valor_total = total_valor
        db.commit()

        print("\n Total a pagar: "+ str(pedido.valor_total))

        print("="*60)
        print("1 Adicionar ao pedido")
        print("2 Editar pedido")
        print("3 Confirmar pedido")
        print("4 Cancelar pedido")
        print("="*60)
        n = read_int()
        try:
            if n == 1:
                clear_screen()
                products = get_products(db)
                make_order(products,db,pedido)
            elif n == 2:
                clear_screen()
                if not itens:
                    clear_screen()
                    print("Pedido vazio!")
                    time.sleep(2)
                    continue
                if itens:
                    clear_screen()
                    edit_order(db, pedido, cliente)
            elif n == 3:
                clear_screen()
                if not itens:
                    print("Pedido vazio!")
                    time.sleep(2)
                    clear_screen()
                    continue
                elif itens:
                    confirm_order(db,cliente,pedido)
                else:
                    clear_screen()
                    print("Que raios de bug vc fez para consegur chegar nessa mensagem?")
                    time.sleep(2)
                    clear_screen()
                    continue

            elif n == 4:
                clear_screen()
                pedido.status = Status.CANCELADO

                for item in pedido.itens:
                    item.produto.estoque += item.quantidade

                clear_screen()
                db.commit()
                db.delete(pedido)
                main(db,cliente)
            else:
                print("Opção inválida!")
                time.sleep(2)
        
        except Exception as e:
            print(f"Erro: {e}")
            input("Pressione ENTER...")

#=|Adição de produtos ao pedido|=#
def make_order(products, db, pedido):
    while True:
        clear_screen()
        try:
            print_products(products)
            print("="*60)
            print("Nome do produto a adicionar")
            print("Deixe vazio para voltar")
            nome_produto = input(">> ").strip()
            if not nome_produto:
                return
            produto = get_product_by_name(db,nome_produto)
            if produto:
                clear_screen()
                print("Quantidade a adicionar")
                order_quantity = read_int()
                stocks = produto.estoque
                if (stocks - order_quantity) >= 0:
                    clear_screen()
                    item_value = produto.preco
                    itens_value = order_quantity *item_value
                    remaining_stock = stocks - order_quantity
                    produto.estoque = remaining_stock
                    
                    order_item = Item_pedido(
                        pedido_id = pedido.id,
                        produto_id = produto.id,
                        quantidade = order_quantity,
                        valor_total = itens_value,
                    )
                    db.add(order_item)
                    try:
                        db.commit()
                    except:
                        db.rollback()
                else:
                    clear_screen()
                    print("Estoque insuficiente!")
                    time.sleep(2)
                
            else:
                clear_screen()
                print("Produto não encontrado!")
                time.sleep(2)
        except Exception as e:
            print(f"Erro: {e}")
            input("Pressione ENTER...")

#=|Edição dos produtos adicionados á lista|=#
def edit_order(db,pedido,cliente):
    while True:
        clear_screen()
        itens = get_itens(db, pedido.id)
        list_order(itens)

        print("Qual produto deseja editar?")
        print("Para voltar deixe vazio...")
        nome_item = input(">> ").strip()
        item = get_item_by_product_name(db,pedido.id,nome_item)
        if item:
            produto = item.produto
            clear_screen()
            print("O que deseja fazer?")
            print("1 Editar quantidade")
            print("2 Remover item da lista")
            print("=" * 60)
            try:
                unit = read_int()
                if unit==1:
                    clear_screen()
                    edit_stock(db,item,produto,pedido,cliente)
                    continue
                elif unit==2:
                    clear_screen()
                    produto.estoque += item.quantidade
                    db.delete(item)
                    db.commit()
                    clear_screen()
                    print("Item excluído!")
                    time.sleep(2)
                    return

                elif unit==0:
                    clear_screen()
                    
                    return
                else:
                    clear_screen()
                    print("Opção inválida!")
                    time.sleep(2)
            except Exception as e:
                print(f"Erro: {e}")
                input("Pressione ENTER...")
        elif not item:
            clear_screen()
            return    
        else:
            clear_screen()
            print("Produto não encontrado!")
            time.sleep(2)

#=|Edição da quantidade de um produto desejado em relação á quantidade no estoque|=#
def edit_stock(db,item,produto,pedido,cliente):
    print("Qual é a quantidade desejada?")
    new_quantity = read_int()
    if new_quantity == 0:
        produto.estoque += item.quantidade
        db.delete(item)    
        db.commit()
        order(db,pedido,cliente)
    elif new_quantity <= (produto.estoque + item.quantidade):
        produto.estoque += item.quantidade
        produto.estoque = produto.estoque - new_quantity
        item.quantidade = new_quantity
        item.valor_total = item.quantidade*produto.preco
        db.commit()
        return
    elif new_quantity > (produto.estoque + item.quantidade):
        print("A quantidade desejada está acima do estoque disponível!")
        time.sleep(2)
        return

#=|Confirmação do pedido e pagamento|=#
def confirm_order(db,cliente,pedido):
    while True:
        clear_screen()
        itens = get_itens(db, pedido.id)
        list_order(itens)
        print("Você quer finalizar o seu pedido e prosseguir ao pagamento(y/n)?")
        answer = str(input(">> "))            
        if answer:
            try:
                if answer == "y":
                    clear_screen()
                    total_final = 0
                    total_valor = 0
                    for item in itens:
                        total_final += item.quantidade
                        total_valor += item.valor_total
                    pedido.quantidade = total_final
                    pedido.valor_total = total_valor

                    for i in range(1, 6):
                        clear_screen()
                        print("Simulando pagamento" + i*".")
                        time.sleep(1)
                    pedido.status = Status.PAGO
                    db.commit()
                    choice(db,cliente)
                elif answer == "n":
                    clear_screen()
                    return
                else:
                    print("Digite uma resposta válida: y(sim) ou n(não)")
                    time.sleep(3)
            except Exception as e:
                print(f"Erro: {e}")
                input("Pressione ENTER...")
        else:
            print("Digite uma resposta válida: y(sim) ou n(não)")
            time.sleep(3)

#=|Escolha pós pedido(Fazer outro pedido ou voltar ao menu)|=#
def choice(db,cliente):
    while True:
        clear_screen()
        print("Seu pedido foi registrado, o que deseja fazer?")
        print("1 Realizar outro pedido")
        print("2 Voltar ao menu")
        unit = read_int()
        if unit:
            try:
                if unit == 1:
                    novo_pedido = Pedidos(
                        cliente_id=cliente.id,
                        quantidade=0,
                        valor_total=0,
                        status=Status.ABERTO
                    )

                    db.add(novo_pedido)
                    db.commit()
                    db.refresh(novo_pedido)

                    order(db,novo_pedido, cliente)
                elif unit == 2:
                    main(db,cliente)
                else:
                    print("Resposta inválida")
                    time.sleep(2)
                    continue
            except Exception as e:
                print(f"Erro: {e}")
                input("Pressione ENTER...")
        else:
            clear_screen()
            print("Resposta inválida!")
            time.sleep(2)
            continue

#=|Inicializador do programa de terminal|=#
forms()


""" Observações: com tempo o sificiente o programa vai encher memória por causa dos 
loops de sair de uma função da ponta e chamar main para o inicio de novo, o mesmo
vale para caso queira realizar novo pedido, estou ciente desses erros mas não 
implementarei correção pois o código de terminal é apenas uma etapa efêmera que será
abandonada depois de realizar a adaptação para web, provavelmente havendo a necessidade
de realizar tudo do zero com novas ferramentas e estruturas.
"""