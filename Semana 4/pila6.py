from collections import deque

# Crear la cola vacía
cola_nombres = deque()

# Ingresar 20 nombres desde teclado
for i in range(20):
    nombre = input(f"Ingrese el nombre #{i + 1}: ")
    cola_nombres.append(nombre)

print("\nCola completa:")
print(list(cola_nombres))

# Aplicar FIFO: sacar el primer nombre ingresado
nombre_eliminado = cola_nombres.popleft()
print(f"\nNombre eliminado (primer ingresado): {nombre_eliminado}")

# Mostrar la cola después de sacar un nombre
print("\nCola actual:")
print(list(cola_nombres))
