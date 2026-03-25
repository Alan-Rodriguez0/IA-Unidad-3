def greedy(products):

    # Solo distancia
    return min(products, key=lambda x: x["distancia"])

# Entrada de datos
productos = []

n = int(input("¿Cuántos productos quieres ingresar? "))

for i in range(n):
    nombre = input("\nNombre del producto: ")
    precio = float(input("Precio: "))
    distancia = float(input("Distancia (km): "))

    productos.append({
        "nombre": nombre,
        "precio": precio,
        "distancia": distancia
    })

# Resultado
mejor_voraz = greedy(productos)

print("\n Búsqueda Voraz (más cercano):")
print(mejor_voraz)
