nombre_gladiador = input("Ingrese el nombre del gladiador: ").strip()
while not nombre_gladiador.isalpha():
    print("Error: nombre inválido. Únicamente se permiten letras")
    nombre_gladiador = input("Ingrese un nuevo nombre para el gladiador: ").strip()

vida_gladiador = 100 
vida_enemigo = 100 
pociones = 3 
daño_base_gladiador = 15 
daño_base_enemigo = 12
turno_gladiador = True 

while vida_gladiador > 0 and vida_enemigo > 0:
    if turno_gladiador:
        print("¡Turno del gladiador!")
        print(f'''
Puntos de vida de {nombre_gladiador}: {vida_gladiador}
Puntos de vida del enemigo: {vida_enemigo}
Pociones restantes: {pociones}''')
        print(f'''
1. Ataque Pesado
2. Ráfaga Veloz
3. Curar
              ''')
        opcion = input("Elija una opción: ")
        while not opcion.isdigit() or int(opcion) > 3 or int(opcion) < 1:
            print("Error: la opción elegida no es válida")
            opcion = input("Elija una opción nuevamente: ")

        match opcion:
            case "1":
                if vida_enemigo < 20:
                    daño = daño_base_gladiador * 1.5
                    vida_enemigo -= int(daño)
                    print("¡Realizaste un golpe crítico!")
                    print(f"¡Atacaste al enemigo por {daño} puntos!")
                else: 
                    vida_enemigo = vida_enemigo - daño_base_gladiador
                    print(f"¡Atacaste al enemigo por {daño_base_gladiador} puntos!")
                turno_gladiador = False
            
            case "2":
                print("¡Iniciaste una ráfaga de golpes!")
                for i in range(3):
                    print("¡Golpe conectado por 5 de daño!")
                    vida_enemigo -= 5
                turno_gladiador = False

            case "3":
                if pociones > 0:
                    print("¡Utilizaste una poción! Curaste 30 puntos de vida")
                    vida_gladiador += 30
                    if vida_gladiador > 100:
                        vida_gladiador = 100
                    pociones -= 1
                else:
                    print("¡No quedan pociones! Pierdes el turno")
                turno_gladiador = False

    else: 
        print("¡Turno del enemigo!")
        print(f"¡El enemigo te atacó por {daño_base_enemigo} puntos de daño!")
        vida_gladiador -= daño_base_enemigo
        turno_gladiador = True

if vida_gladiador > 0:
    print(f"¡VICTORIA! {nombre_gladiador} ha ganado la batalla")
elif vida_gladiador <= 0:
    print(f"DERROTA. {nombre_gladiador} ha caído en combate")
    


