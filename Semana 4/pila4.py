pilaFia = []
pilaFia2 = []

for i in range(1,6):
    pilaFia.append(i)


print("Pila inicial:", pilaFia)

# Números a eliminar
numeros_a_eliminar = [3, 7]
temp = 0

for sacarD in numeros_a_eliminar:
    print(f"\nEliminando el número {sacarD}...")
    pilaFia2 = []  # Reiniciar pila temporal para cada eliminación
    
    # Sacar elementos hasta encontrar el número deseado
    encontrado = False
    while pilaFia:
        temp = pilaFia.pop()
        if temp == sacarD:
            print(f"¡Número {sacarD} eliminado!")
            encontrado = True
            break
        else:
            pilaFia2.append(temp)
    
    if not encontrado:
        print(f"El número {sacarD} no se encontró en la pila")
    
    print("Pila después de eliminar el número:", pilaFia)
    print("Elementos guardados temporalmente:", pilaFia2)
    
    # Restaurar los elementos en el orden original
    while pilaFia2:
        pilaFia.append(pilaFia2.pop())
    
    print("Pila restaurada (sin el número eliminado):", pilaFia)

print(f"\nPila final después de eliminar {numeros_a_eliminar}:", pilaFia)
