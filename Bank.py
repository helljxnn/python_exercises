
# Lista que almacenará todos los clientes
clients = []

# Función para generar un número de cuenta único
def generate_account_number():
    return len(clients) + 1001  # 1001, 1002, 1003

# Registrar cliente
def register_client():
    name = input("Ingrese el nombre del cliente: ").strip()
    if not name:
        print("El nombre no puede estar vacío.")
        return

    balance = float(input("Ingrese el saldo inicial (mínimo $100000): "))
    if balance < 100000:
        print("Saldo inicial no válido.")
        return

    # Limitar máximo 3 cuentas por cliente
    existing_accounts = [c for c in clients if c['name'] == name]
    if len(existing_accounts) >= 3:
        print("El cliente ya tiene el máximo de 3 cuentas.")
        return

    account_number = generate_account_number()
    client = {
        "name": name,
        "account": account_number,
        "balance": balance,
        "total_deposit": balance,
        "total_withdrawn": 0
    }
    clients.append(client)
    print(f"Cliente registrado con éxito. Número de cuenta: {account_number}")

# Consultar saldo por número de cuenta
def check_balance():
    account = int(input("Ingrese el número de cuenta: "))
    client = next((c for c in clients if c['account'] == account), None) #obtener el siguiente elemento de un iterador
    if client:
        print(f"Saldo actual de {client['name']}: ${client['balance']}")
    else:
        print("Cuenta no encontrada.")

# Realizar depósito o retiro
def make_transaction():
    account = int(input("Ingrese el número de cuenta: "))
    client = next((c for c in clients if c['account'] == account), None)
    if not client:
        print("Cuenta no encontrada.")
        return

    print("1. Depósito\n2. Retiro")
    option = input("Seleccione una opción: ")

    try:
        amount = float(input("Ingrese el monto: "))
        if amount <= 0:
            print("El monto debe ser mayor a cero.")
            return

        if option == "1":
            client["balance"] += amount
            client["total_deposit"] += amount
            print("Depósito realizado con éxito.")
        elif option == "2":
            if amount % 10000 != 0:
                print("El retiro debe ser múltiplo de 10.000.")
                return
            if client["balance"] - amount < 0:
                print("Fondos insuficientes (no se permiten sobregiros).")
                return
            client["balance"] -= amount
            client["total_withdrawn"] += amount
            print("Retiro realizado con éxito.")
        else:
            print("Opción no válida.")
    except ValueError:
        print("Monto inválido, debe ser numérico.")

# Mostrar todos los clientes
def show_clients():
    if not clients:
        print("No hay clientes registrados.")
    else:
        print("\n--- Lista de clientes ---")
        for c in clients:
            print(f"{c['name']} - Cuenta {c['account']} - Saldo: ${c['balance']}")

# Generar reporte por cliente
def client_report():
    name = input("Ingrese el nombre del cliente: ").strip()
    accounts = [c for c in clients if c['name'] == name]
    if not accounts:
        print("Cliente no encontrado.")
        return

    print(f"\n--- Reporte del cliente {name} ---")
    for c in accounts:
        print(f"Cuenta {c['account']}:")
        print(f"  Total depositado: ${c['total_deposit']}")
        print(f"  Total retirado: ${c['total_withdrawn']}")
        print(f"  Saldo actual: ${c['balance']}")

# Menú principal
def menu():
    while True:
        print("\n--- MENÚ PRINCIPAL ---")
        print("1. Registrar cliente")
        print("2. Consultar saldo")
        print("3. Realizar depósito/retiro")
        print("4. Mostrar clientes")
        print("5. Generar reporte por cliente")
        print("6. Salir")

        option = input("Seleccione una opción: ")

        if option == "1":
            register_client()
        elif option == "2":
            check_balance()
        elif option == "3":
            make_transaction()
        elif option == "4":
            show_clients()
        elif option == "5":
            client_report()
        elif option == "6":
            print("Gracias por usar el sistema. ¡Hasta luego!")
            break
        else:
            print("Opción no válida, intente nuevamente.")

# Ejecutar programa
menu()
