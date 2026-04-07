lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""
martes1 = ""
martes2 = ""
martes3 = ""

nombre_operador = input("Ingrese el nombre del operador: ").strip() 
while not nombre_operador.isalpha():
    print("Error: El nombre ingresado no es válido.")
    nombre_operador = input("Ingrese el nombre del operador nuevamente: ").strip()

opcion = ""
while opcion != "5":
    print('''
1. Reservar turno
2. Cancelar turno 
3. Ver agenda del día
4. Ver resumen general
5. Cerrar sistema      
          ''')
    opcion = input("Ingrese una opción: ")
    while not opcion.isdigit() or int(opcion) > 5 or int(opcion) < 1:
        print("Error! Debés ingresar una opción correcta.")
        opcion = input("Ingrese nuevamente una opción: ")
   
    match opcion:
        case "1":
            dia = input("Elija el día que desea\n1. Lunes\n2. Martes\n")
            while not dia.isdigit() or int(dia) > 2 or int(dia) < 1:
                print("Error! Debés ingresar una opción correcta.")
                dia = input("Elija el día que desea\n1. Lunes\n2. Martes\n")
            nombre_paciente = input("Ingrese el nombre del paciente: ").strip().lower()
            while not nombre_paciente.isalpha():
                print("Error: El nombre ingresado no es válido.")
                nombre_paciente = input("Ingrese el nombre del paciente nuevamente: ").strip().lower()
            match dia:
                case "1":
                    if nombre_paciente == lunes1 or nombre_paciente == lunes2 or nombre_paciente == lunes3 or nombre_paciente == lunes4:
                        print("El paciente ya cuenta con un turno ese día.")
                    else:
                        if lunes1 == "":
                            lunes1 = nombre_paciente
                            print("El turno se reservó exitosamente.")
                        elif lunes2 == "":
                            lunes2 = nombre_paciente
                            print("El turno se reservó exitosamente.")
                        elif lunes3 == "":
                            lunes3 = nombre_paciente
                            print("El turno se reservó exitosamente.")
                        elif lunes4 == "":
                            lunes4 = nombre_paciente
                            print("El turno se reservó exitosamente.")
                        else:
                            print("No hay turnos disponibles para ese día.")
                case "2":
                    if nombre_paciente == martes1 or nombre_paciente == martes2 or nombre_paciente == martes3:
                        print("El paciente ya cuenta con un turno ese día.")
                    else:
                        if martes1 == "":
                            martes1 = nombre_paciente
                            print("El turno se reservó exitosamente.")
                        elif martes2 == "":
                            martes2 = nombre_paciente
                            print("El turno se reservó exitosamente.")
                        elif martes3 == "":
                            martes3 = nombre_paciente
                            print("El turno se reservó exitosamente.")
                        else:
                            print("No hay turnos disponibles para ese día.")

        case "2":
            dia_cancelar = input("Elija el día en que desea cancelar el turno\n1. Lunes\n2. Martes\n")
            while not dia_cancelar.isdigit() or int(dia_cancelar) > 2 or int(dia_cancelar) < 1:
                print("Error! Debés ingresar una opción correcta.")
                dia_cancelar = input("Elija el día en que desea cancelar el turno\n1. Lunes\n2. Martes\n")
            nombre_paciente_cancelar = input("Ingrese el nombre del paciente: ").strip().lower()
            while not nombre_paciente_cancelar.isalpha():
                print("Error: El nombre ingresado no es válido.")
                nombre_paciente_cancelar = input("Ingrese el nombre del paciente nuevamente: ").strip().lower()
            match dia_cancelar:
                case "1":
                    if nombre_paciente_cancelar == lunes1:
                        lunes1 = ""
                        print("El turno se canceló exitosamente.")
                    elif nombre_paciente_cancelar == lunes2:
                        lunes2 = ""
                        print("El turno se canceló exitosamente.")
                    elif nombre_paciente_cancelar == lunes3:
                        lunes3 = ""
                        print("El turno se canceló exitosamente.")
                    elif nombre_paciente_cancelar == lunes4:
                        lunes4 = ""
                        print("El turno se canceló exitosamente.")
                    else:
                        print("El paciente no cuenta con un turno ese día.")
                case "2":
                    if nombre_paciente_cancelar == martes1:
                        martes1 = ""
                        print("El turno se canceló exitosamente.")
                    elif nombre_paciente_cancelar == martes2:
                        martes2 = ""
                        print("El turno se canceló exitosamente.")
                    elif nombre_paciente_cancelar == martes3:
                        martes3 = ""
                        print("El turno se canceló exitosamente.")
                    else:
                        print("El paciente no cuenta con un turno ese día.")

        case "3":
            agenda_dia = input("Elija que día desea ver la agenda\n1. Lunes\n2. Martes\n")
            while not agenda_dia.isdigit() or int(agenda_dia) > 2 or int(agenda_dia) < 1:
                print("Error! Debés ingresar una opción correcta.")
                agenda_dia = input("Elija que día desea ver la agenda\n1. Lunes\n2. Martes\n")
            match agenda_dia:
                case "1":
                    if lunes1 == "":
                      print("Turno 1: disponible")
                    else: 
                        print(f"Turno 1: {lunes1}")
                    if lunes2 == "":
                        print("Turno 2: disponible")
                    else: 
                        print(f"Turno 2: {lunes2}")
                    if lunes3 == "":
                        print("Turno 3: disponible")
                    else: 
                        print(f"Turno 3: {lunes3}")
                    if lunes4 == "":
                        print("Turno 4: disponible")
                    else: 
                        print(f"Turno 4: {lunes4}")
                case "2":
                    if martes1 == "":
                      print("Turno 1: disponible")
                    else: 
                        print(f"Turno 1: {martes1}")
                    if martes2 == "":
                      print("Turno 2: disponible")
                    else: 
                        print(f"Turno 2: {martes2}")
                    if martes3 == "":
                      print("Turno 3: disponible")
                    else: 
                        print(f"Turno 3: {martes3}")

        case "4":
            dias_disponibles_lunes = 0
            dias_ocupados_lunes = 0
            dias_disponibles_martes = 0
            dias_ocupados_martes = 0
            if lunes1 == "":
                print("Lunes turno 1: disponible")
                dias_disponibles_lunes += 1
            else: 
                print(f"Lunes turno 1: {lunes1}")
                dias_ocupados_lunes += 1
            if lunes2 == "":
                print("Lunes turno 2: disponible")
                dias_disponibles_lunes += 1
            else: 
                print(f"Lunes turno 2: {lunes2}")
                dias_ocupados_lunes += 1
            if lunes3 == "":
                print("Lunes turno 3: disponible")
                dias_disponibles_lunes += 1
            else: 
                print(f"Lunes turno 3: {lunes3}")
                dias_ocupados_lunes += 1
            if lunes4 == "":
                print("Lunes turno 4: disponible")
                dias_disponibles_lunes += 1
            else: 
                print(f"Lunes turno 4: {lunes4}")
                dias_ocupados_lunes += 1
            if martes1 == "":
                print("Martes turno 1: disponible")
                dias_disponibles_martes += 1
            else: 
                print(f"Martes turno 1: {martes1}")
                dias_ocupados_martes += 1
            if martes2 == "":
                print("Martes turno 2: disponible")
                dias_disponibles_martes += 1
            else: 
                print(f"Martes turno 2: {martes2}")
                dias_ocupados_martes += 1
            if martes3 == "":
                print("Martes turno 3: disponible")
                dias_disponibles_martes += 1
            else: 
                 print(f"Martes turno 3: {martes3}")
                 dias_ocupados_martes += 1
            if dias_ocupados_lunes > dias_ocupados_martes:
                print(f'''
El lunes es el día más ocupado:
{dias_ocupados_lunes} turnos ocupados
{dias_disponibles_lunes} turnos disponibles
                      ''')
            elif dias_ocupados_lunes == dias_ocupados_martes:
                print(f'''
Ambos días cuentan con la misma ocupación
El lunes cuenta con {dias_ocupados_lunes} turnos ocupados y {dias_disponibles_lunes} turnos disponibles
El martes cuenta con {dias_ocupados_martes} turnos ocupados y {dias_disponibles_martes} turnos disponibles
                      ''')
            else:
                print(f'''
El martes es el día más ocupado:
{dias_ocupados_martes} turnos ocupados
{dias_disponibles_martes} turnos disponibles
                      ''')
            
        case "5":
            print("¡Gracias por visitar nuestro portal!")
print("Hasta luego")
