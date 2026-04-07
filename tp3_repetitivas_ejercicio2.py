usuario = "XXXXXXXXXX"
clave = "YYYYYYYYY"
contador = 1

while usuario != "alumno" or clave != "python123":
    if contador == 4:
        print("Cuenta bloqueada")
        break
    usuario = input("Usuario: ")
    clave = input("Clave: ")
    contador += 1

opcion = ""
while opcion != "4":
    print('''
              1. Ver estado de inscripción
              2. Cambiar clave
              3. Mostrar mensaje motivacional
              4. Salir
              ''')
    opcion = input("Ingrese una opción: ")
    while not opcion.isdigit() or int(opcion) > 4 or int(opcion) < 1:
        print("Error! Debés ingresar una opción correcta.")
        opcion = input("Ingrese nuevamente una opción: ")
    match opcion:
        case "1":
            print("Inscripto.")
        case "2":
            nueva_clave = input("Ingrese una nueva clave (mínimo 6 caracteres): ")
            while len(nueva_clave) < 6:
                print("La clave debe contener 6 caracteres como mínimo")
                nueva_clave = input("Ingrese nuevamente una nueva clave : ")
            confirmacion = input("Ingrese la clave nuevamente para confirmar: ")
            if nueva_clave == confirmacion:
                print("Se realizo el cambio de clave exitosamente")
            else:
                print("No hubo coincidencia. Por favor, intentelo nuevamente")
        case "3":
            print("Todo es esfuerzo, no suerte...")
        case "4":
            print("Saliendo...")
print("¡Hasta luego!")