#sistema cafeteria COFFEE SHOPS TIA ROSA

# Listas em memória
clientes = []
produtos = []
pedidos = []

# =====================
# Funções principais
# =====================

# Função para cadastrar clientes
def cadastrar_clientes(nome, email, cpf):
    cliente = {
        "nome": nome,
        "email": email,
        "cpf": cpf
    }
    clientes.append(cliente)
    print("✅ Cliente cadastrado com sucesso!")

# Função para listar clientes
def listar_clientes():
    print("\n=== Lista de Clientes Cadastrados ===")
    if not clientes:
        print("Nenhum cliente cadastrado.")
    else:
        for c in clientes:
            print(f"👤 Nome: {c['nome']} | Email: {c['email']} | CPF: {c['cpf']}")

# Cadastrando alguns clientes para teste
cadastrar_clientes("Ruan", "feliperuan@gmail.com", "12156985320")
cadastrar_clientes("Bryan", "bryansousa08@gmail.com", "10402166250")
cadastrar_clientes("Vanessa", "vanessasilva01@gmail.com", "968549657")
cadastrar_clientes("Amanda", "amandafernanda@gmail.com", "85962431544")

# Função para cadastrar produtos
def cadastrar_produtos(nome, preco, ingredientes):
    produto = {
        "nome": nome,
        "preco": float(preco),
        "ingredientes": ingredientes
    }
    produtos.append(produto)
    print("✅ Produto cadastrado com sucesso!")

# Função para listar produtos
def listar_produtos():
    print("\n=== Lista de produtos ===")
    if not produtos:
        print("Nenhum produto cadastrado.")
    else:
        for p in produtos:
            print(f"☕ Produto: {p['nome']} | Preço: R${p['preco']:.2f} | Ingredientes: {p['ingredientes']}")

# Cadastrando alguns produtos para teste
cadastrar_produtos("cafe_expresso", "5.00", "cafe_moido, agua_quente")
cadastrar_produtos("cafe_com_leite", "6.00", "cafe_expresso, leite_quente")
cadastrar_produtos("cappuccino", "7.50", "cafe_expresso, leite_vaporizado, espuma_de_leite, canela")
cadastrar_produtos("mocha", "12.00", "cafe_expresso, leite, calda_de_chocolate, chantilly")
cadastrar_produtos("affogato", "18.50", "bola_de_sorvete, cafe_expresso_quente_por_cima")
cadastrar_produtos("cafe_gelado", "16.00", "cafe_coado, gelo, leite, açucar")

# Função para registrar pedidos
def registrar_pedidos(nome_cliente, nome_produto, data):
    pedido = {
        "cliente": nome_cliente,
        "produto": nome_produto,
        "data": data
    }
    pedidos.append(pedido)
    print("✅ Pedido registrado com sucesso!")

# Função para listar pedidos
def listar_pedidos():
    print("\n=== Pedidos registrados ===")
    if not pedidos:
        print("Nenhum pedido cadastrado.")
    else:
        for p in pedidos:
            print(f"📦 Cliente: {p['cliente']} | Produto: {p['produto']} | Data: {p['data']}")

# Cadastrando alguns pedidos para teste        
registrar_pedidos("bryan", "cappuccino", "27/7/2025")
registrar_pedidos("ruan", "cafe_expresso", "28/7/2025")
registrar_pedidos("vanessa", "affogato", "30/7/2025")
registrar_pedidos("amanda", "cafe_gelado", "31/7/2025")

# =====================
# Funções principais
# =====================

#menu principal
def menu_principal():
    while True:
        print("\n===== COFFEE SHOPS TIA ROSA =====")
        print("--- MENU PRINCIPAL ---")
        print("1- Cadastrar clientes")
        print("2- Listar clientes")
        print("3- Cadastrar produtos")
        print("4- Listar produtos")
        print("5- Registrar pedidos")
        print("6- Listar pedidos")
        print("0- Sair")
        print("------------------------")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            nome = input("Nome do cliente: ")
            email = input("Email do cliente: ")
            cpf = input("CPF do cliente: ")
            cadastrar_clientes(nome, email, cpf)

        elif opcao == "2":
            listar_clientes()

        elif opcao == "3":
            nome = input("Nome do produto: ")
            preco = input("Preço do produto: ")
            ingredientes = input("Ingredientes: ")
            cadastrar_produtos(nome, preco, ingredientes)

        elif opcao == "4":
            listar_produtos()

        elif opcao == "5":
            nome_cliente = input("Nome do cliente: ")
            nome_produto = input("Nome do produto: ")
            data = input("data:")
            registrar_pedidos(nome_cliente,nome_produto,data)

        elif opcao == "6":
            listar_pedidos()

        elif opcao == "0":
            print("Saindo do sistema...")
            break

        else:
            print("Opção inválida. Tente novamente.")

# Executar o sistema
menu_principal()