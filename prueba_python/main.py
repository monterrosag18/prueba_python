import csv
import os
from prueba import cargar_libros
from prueba import registrar_producto, registrar_venta, reporte_ingresos, mostrar_libro, reporte_por_autor, eliminar_libro

#menu that loads at startup
def main():
    productos = cargar_libros()
    while True:
        print("\n Welcome to the national bookstore")
        print("Comprehensive Inventory and Sales Management System with Reports")
        print("\n=== Main Menu ===")
        print("1. Register book")
        print("2. Register book sale")
        print("3. Income report")
        print("4. Show inventory")
        print("5. Sales report by author")
        print("6. Delete book")
        
        print("0. Exit")
        option = input("Option: ")
        if option == "1":
            registrar_producto(productos)
        elif option == "2":
            registrar_venta(productos)
        elif option == "3":
            reporte_ingresos()
        elif option == "4":
            mostrar_libro()
        elif option == "5":
            reporte_por_autor() 
        elif option == "6":
             eliminar_libro() 
        elif option == "0":
            print("BYe Bye Bye !")
            break
        else:
            print("Invalid option")


# Start the entire program

if __name__ == "__main__":
    main()