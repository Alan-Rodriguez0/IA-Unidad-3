def a_star(products):

    # Combina precio + distancia
    return min(products, key=lambda x: x["precio"] + x["distancia"])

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
mejor_astar = a_star(productos)

print("\n A* (mejor balance precio + distancia):")
print(mejor_astar)
