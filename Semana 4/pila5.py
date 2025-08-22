# Crear la pila vacía
pila_nombres = []

# Ingresar 20 nombres desde teclado
for i in range(20):
    nombre = input(f"Ingrese el nombre #{i + 1}: ")
    pila_nombres.append(nombre)

print("\nPila completa:")
print(pila_nombres)

# Aplicar LIFO: sacar el último nombre ingresado
nombre_eliminado = pila_nombres.pop()
print(f"\nNombre eliminado (último ingresado): {nombre_eliminado}")

# Mostrar la pila después de sacar un nombre
print("\nPila actual:")
print(pila_nombres)
