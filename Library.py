# Lista para guardar los libros
books = []

#Definir las funciones a usar

#Función para añadír libro
def add_book():
    print("\n ---- Registrar un nuevo libro ----")
    try: #manejo de errores con try y except
        title = input("Ingresa el nombre del libro: ").strip() #usamos strip para eliminar los espacios en blaco
        author = input("Ingresa el nombre del autor: ").strip()
        year = int(input("Ingresa el año de publicación: "))
        price = float(input("Ingresa el precio del libro: "))
        
        #Condicionales para manejar errores al ingresar los datos
        if not title or not author or year <= 0 or price <= 0:
            print("Datos inválidos. ¡Intente de nuevo!")
            return
        
        book = {"title": title, "author": author, "year": year, "price": price} #creamos el diccionario para guardar los datos clave valor
        books.append(book) #usamos append para añádir el diccionario dentro de la lista 
        print("Libro registrado exitosamente!")
    except ValueError: #Manejamos el error
        print("Los datos deben ser números válidos!")
        

#Función para buscar libro
def search_book():
    print("\n ---- Buscar Libro ---- ")
    title = input("Ingrese el titulo del libro: ").strip()  
    for book in books:
        if book["title"].lower() == title.lower():
            print(f"| Titulo: {book['title']} |-| Autor: {book['author']} |-| Año: {book['year']} |-| Precio: {book['price']} |")
            return
    print("No se encontró el libro")


#Función para eliminar libro
def delete_book():
    print("\n ---- Eliminar Libro ---- ")
    title = input("Ingrese el titulo del libro a eliminar: ").strip()  
    for book in books:
        if book["title"].lower() == title.lower():
            books.remove(book)
            print("Libro eliminado exitosamente!")
            return  # se agrega para salir del bucle tras eliminar
    print("No se encontró el libro")


#Función para mostrar todos los libros
def show_books():
    print("\n ---- Lista de Libros ---- ")     
    if not books:
        print("No hay libros registrados")
    else:
        for i, book in enumerate(books, start=1): #Usamos enumerate para enumerar los libros y le decimos que inicie en 1
            print(f"{i}. {book['title']} - {book['author']} (${book['price']})")


#Función para generar reporte del inventario
def generate_report():
    print("\n--- Reporte del inventario ---")
    if not books:
        print("No hay libros registrados.")
        return

    prices = [book["price"] for book in books]
    total = len(books)
    average = sum(prices) / total #Promedio
    most_expensive = max(books, key=lambda x: x["price"]) #Usamos lambda como función anonima para compararx|
    cheapest = min(books, key=lambda x: x["price"])

    print(f"Total de libros: {total}")
    print(f"Precio promedio: ${average:.2f}") #Redondeamos a 2 cifras 
    print(f"Libro más caro: {most_expensive['title']} (${most_expensive['price']})")
    print(f"Libro más barato: {cheapest['title']} (${cheapest['price']})")


#Función principal del menú
def menu():
    while True:
        print("""
              ---- MENÚ ----
              1. Registrar libro
              2. Consultar libro
              3. Eliminar libro
              4. Mostrar todos los libros
              5. Generar reporte
              6. Salir
              """) #usamos estas comillas para imprimir sin necesidad de hacer un salto de linea con \n
        
        option = input("Elige una opción: ").strip()

        if option == "1":
            add_book()
        elif option == "2":
            search_book()
        elif option == "3":
            delete_book()
        elif option == "4":
            show_books()
        elif option == "5":
            generate_report()
        elif option == "6":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")


# Inicia el programa
menu()
