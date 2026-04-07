energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
intentos_spam = 0

nombre_agente = input("Ingrese el nombre del agente: ").strip()
while not nombre_agente.isalpha():
    print("Error: nombre inválido")
    nombre_agente = input("Ingrese el nombre del agente nuevamente: ").strip()

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:
    if alarma == True and tiempo <= 3:
        print("¡Sistema bloqueado!")
        break
    else:
        print("Estado del agente: ")
        print(f"Tiempo: {tiempo}")
        print(f"Energía: {energia}")
        print(f"Cerraduras abiertas: {cerraduras_abiertas}")
        print(f"Codigo parcial: {codigo_parcial}")
        print('''
1. Forzar cerradura (costo: -20 energía, -2 tiempo)
2. Hackear panel (costo: -10 energía, -3 tiempo)
3. Descansar (costo: +15 energía (máx 100), -1 tiempo; si alarma ON: -10 energía extra)        
          ''')
        opcion = input("Elige una opción: ")
        while not opcion.isdigit() or int(opcion) > 3 or int(opcion) < 1:
            print("Error: la opción elegida es inválida")
            opcion = input("Elige una opción nuevamente: ")

    match opcion:
        case "1":
            if intentos_spam >= 2:
                energia -= 20
                tiempo -= 2
                alarma = True
                print("Se ha trabado la cerradura por demasiados intentos seguidos")
            else:
                if energia < 40:
                    riesgo_alarma = input("¡Hay riesgo de alarma! Elige un número del 1 al 3: ")
                    while not riesgo_alarma.isdigit() or int(riesgo_alarma) < 1 or int(riesgo_alarma) > 3:
                        print("Error: el número elegido es inválido")
                        riesgo_alarma = input("Elige un número nuevamente: ")
                    if riesgo_alarma == "3":
                        alarma = True
                        print("¡La alarma se ha activado!")
                if not alarma: 
                    cerraduras_abiertas += 1
                    print("¡Se ha abierto una cerradura!")
                energia -= 20
                tiempo -= 2
            intentos_spam += 1

        case "2":
            energia -= 10
            tiempo -= 3
            intentos_spam = 0
            for i in range(4):
                letra = input("Ingrese una letra para el código: ").strip()
                while not letra.isalpha() or len(letra) != 1:
                    print("Error: debes ingresar una letra")
                    letra = input("Ingrese nuevamente una letra para el código: ").strip()
                codigo_parcial = codigo_parcial + letra
                if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
                    print("¡Muy bien! Se ha abierto una cerradura")
                    cerraduras_abiertas += 1
                    codigo_parcial = ""

        case "3":
            energia +=15
            if energia > 100:
                energia = 100
            tiempo -= 1
            if alarma:
                energia -= 10
            intentos_spam = 0
            print("Has descansado y recuperado 15 puntos de energía.")

if cerraduras_abiertas == 3:
    print("¡VICTORIA! Has podido abrir la boveda a tiempo")
elif alarma and tiempo <= 3:
    print("¡DERROTA! Se ha bloqueado el sistema")
else: 
    print("¡DERROTA! Te has quedado sin energía  y/o sin tiempo")