precio_final = 0
precio_final_sindto = 0
ahorro_total = 0

nombre = input("Ingrese su nombre: ").strip()
while not nombre.isalpha():
    print("Error! El nombre solo debe contener letras.")
    nombre = input("Ingrese nuevamente su nombre: ").strip()

cantidad = input("Ingrese la cantidad de productos a comprar: ")
while not cantidad.isdigit() or cantidad == "0":
    print("Error! Ingrese un número entero mayor a 0 para la cantidad. ")
    cantidad = input("Ingrese la cantidad de productos a comprar: ")
cantidad = int(cantidad)

for i in range(1, cantidad + 1):
    precio = input(f"Ingrese el precio del producto {i}: ")
    while not precio.isdigit() or precio == "0":
        print("Error! Ingrese un número entero positivo.")
        precio = input(f"Ingrese el precio del producto {i}: ")
    precio = int(precio)
    descuento = input("¿El producto tiene descuento? (S/N): ").upper()
    while descuento != "S" and descuento != "N":
        print("Error! Se debe ingresar 'S' para afirmar o 'N' para negar.")
        descuento = input("¿El producto tiene descuento? (S/N): ").upper()
    if descuento == "S":
        precio_con_dto = precio * 0.9
        ahorro_unidad = precio * 0.1
        precio_final += precio_con_dto
        ahorro_total += ahorro_unidad
        precio_final_sindto += precio
    else:
        precio_final += precio
        precio_final_sindto += precio

print(f"Cliente: {nombre}")
print(f"Cantidad de productos: {cantidad}")
print(f"Precio total sin descuento: ${precio_final_sindto}")
print(f"Precio total con descuentos: ${precio_final}")
print(f"Ahorro total: ${ahorro_total}")
promedio = precio_final / cantidad
print(f"Precio promedio: ${promedio:.2f}")