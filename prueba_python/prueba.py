import csv
from datetime import datetime
import os


# file CSV
product_file = "productos.csv"
sales_file = "ventas.csv"


def load_books():
##Read products from the products.csv file and return a dictionary
    products = {}
    try:
        with open(product_file, newline="", encoding="utf-8") as f:
            lector = csv.DictReader(f)
            for fila in lector:
                products[fila["id"]] = {
                    "title": fila["title"],
                    "author": fila["author"],
                    "categoria": fila["categoria"],
                    "precio": float(fila["precio"]),
                    "stock": int(fila["stock"])
                }
    except FileNotFoundError:
        print("No existe productos.csv, se creará vacío.")
    return products

def guardar_productos(productos):
## Save the product dictionary in the CSV file
    with open(product_file, "w", newline="", encoding="utf-8") as f:
        campos = ["id", "title", "auhtor", "categoria", "precio", "stock"]
        escritor = csv.DictWriter(f, fieldnames=campos)
        escritor.writeheader()
        for producto_id, datos in productos.items():
            fila = {"id": producto_id, **datos}
            escritor.writerow(fila)

def guardar_venta(venta):
##Add a sale to the CSV file
    try:
        existe = open(sales_file).readline()
    except FileNotFoundError:
        existe = ""
    with open(sales_file, "a", newline="", encoding="utf-8") as f:
        campos = ["id", "fecha", "cliente", "producto", "cantidad", "descuento", "bruto", "neto"]
        escritor = csv.DictWriter(f, fieldnames=campos)
        if not existe:  # If the file was empty, write at the beginning
            escritor.writeheader()
        escritor.writerow(venta)

def cargar_ventas():
###Read all sales from the CSV file
    ventas = []
    try:
        with open(sales_file, newline="", encoding="utf-8") as f:
            lector = csv.DictReader(f)
            for fila in lector:
                ventas.append({
                    "id": fila["id"],
                    "fecha": fila["fecha"],
                    "cliente": fila["cliente"],
                    "producto": fila["producto"],
                    "cantidad": int(fila["cantidad"]),
                    "descuento": float(fila["descuento"]),
                    "bruto": float(fila["bruto"]),
                    "neto": float(fila["neto"])
                })
    except FileNotFoundError:
        print("[Info] No existe ventas.csv, se creará vacío.")
    return ventas

# Main functions


def registrar_producto(productos):
    pid = input("ID: ")
    if pid in productos:
        print("Ya existe ese ID.")
        return
    title = input("Título: ")
    author = input("Autor: ")
    categoria = input("Categoría: ")
    precio = float(input("Precio: "))
    stock = int(input("Stock: "))
    productos[pid] = {"title": title, "author": author, "categoria": categoria, "precio": precio, "stock": stock}
    guardar_productos(productos)
    print("Producto guardado en CSV.")

##record sales
def registrar_venta(productos):
    cliente = input("Cliente: ")
    pid = input("ID producto: ")
    if pid not in productos:
        print("No existe ese producto.")
        return
    cantidad = int(input("Cantidad: "))
    if cantidad > productos[pid]["stock"]:
        print("Stock insuficiente.")
        return
    descuento = input("Descuento (ej: 0.1 o 10): ")
    if descuento:
        descuento = float(descuento)
        if descuento > 1: descuento = descuento/100
    else:
        descuento = 0
    precio_unit = productos[pid]["precio"]
    bruto = precio_unit * cantidad
    neto = bruto * (1 - descuento)
    venta = {
        "id": f"S{len(cargar_ventas())+1:03d}",
        "fecha": datetime.now().strftime("%Y-%m-%d"),
        "cliente": cliente,
        "producto": pid,
        "cantidad": cantidad,
        "descuento": descuento,
        "bruto": round(bruto,2),
        "neto": round(neto,2)
    }
    guardar_venta(venta)
    productos[pid]["stock"] -= cantidad
    guardar_productos(productos)
    print("Venta registrada en CSV.")

#shows income
def reporte_ingresos():
    ventas = cargar_ventas()
    bruto = sum(v["bruto"] for v in ventas)
    neto = sum(v["neto"] for v in ventas)
    print("\nIngresos Totales:")
    print(f"Bruto: {bruto} ")
    print(f"Neto: {neto} ")
    print(f"Descuentos aplicados: {bruto-neto} ")
    
##shows the inventory I have
def mostrar_libro():
    with open(product_file, "r", encoding="utf-8") as f:
        lector = csv.DictReader(f)
        for fila in lector:
            print(fila)
            
def reporte_por_autor():
    
    print("\nVentas agrupadas por author:")
    if not cargar_ventas:
        print("No hay ventas registradas")
        return
    author = {}
    for v in cargar_ventas:
        if v["autor"] not in author:
            author[v["autor"]] = {"bruto": 0, "neto": 0, "unidades": 0}
        author[v["author"]]["bruto"] += v["bruto"]
        author[v["author"]]["neto"] += v["neto"]
        author[v["author"]]["unidades"] += v["cantidad"]
    for author, datos in author.items():
        print(f"Autor: {author} | Unidades: {datos['unidades']} | Bruto: ${datos['bruto']} | Neto: ${datos['neto']}")
        
def eliminar_libro():
    print("\n eliminar producto")
    
    nombre = input("Digita el Id a eliminar").strip
    
    respuesta = input(f"esta seguro que desea eliminar '{nombre}'? (S/N):  ")
    
    
    
    if respuesta.upper() == "S":
        eliminar_libro(product_file, nombre)
    else:
        print("Eliminacion cancelada")
    
    
    
        
        
    
    

