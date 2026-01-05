from products import create_product, list_products


def menu():
    print("\n=== INVENTORY BASIC ===")
    print("1) Agregar producto")
    print("2) Listar productos")
    print("0) Salir")


def option_add():
    name = input("Nombre: ")

    try:
        quantity = int(input("Cantidad: "))
        price = float(input("Precio: "))
    except ValueError:
        print("Cantidad y precio deben ser números")
        return

    product = create_product(name, quantity, price)
    print(f"Producto creado con ID {product[0]}")


def option_list():
    rows = list_products()
    if not rows:
        print(" No hay productos aún.")
        return
    print("\nID | Nombre | Cantidad | Precio | Creado")
    print("-" * 60)
    for r in rows:
        print(
            f"{r['id']} | {r['name']} | {r['quantity']} | {r['price']} | {r['created_at']}"
        )


def main():
    while True:
        menu()
        choice = input("Elige una opción: ").strip()

        if choice == "1":
            option_add()
        elif choice == "2":
            option_list()
        elif choice == "0":
            print("Chao")
            break
        else:
            print(" Opción inválida")


if __name__ == "__main__":
    main()
