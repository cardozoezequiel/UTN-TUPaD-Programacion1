#===============================================================================
#                       EJERCICIO  1
#===============================================================================

#Pido nombre del cliente
cliente = input("Ingrese nombre: ").strip()

#Valido con while que el nombre tenga letras y no este vacio
while cliente == "" or not cliente.isalpha():
    print("Error, ingrese un nombre no vacio y con solo letras")
    cliente = input("Ingrese nombre: ").strip()

#Pido cantidad de productos como string. Para poder validar luego
cantidad_str = input("Ingrese cantidad de productos a comprar: ").strip()

#Valido con whihle que la cantidad sea numero entero positivo
while not cantidad_str.isdigit() or int(cantidad_str) == 0:                     
    print("Error, ingrese un numero entero positivo")                            
    cantidad_str = input("Ingrese cantidad de productos a comprar: ").strip()    

#Convertimos la variable cantidad_str (string) a tipo entero (int)
cantidad_int = int(cantidad_str)

#Defino variables de total con y sin descuento en 0, para luego ir sumando dentro de las mismas  y mostrarlas al final
total_sin_descuento = 0
total_con_descuento = 0.0

#Defino variable productos en vacio para luego ir agregando como string los productos listado y mostrarlos al final
productos = ""

#Armo el bucle for para recorrer la cantidad de prodcutos ingresados
#Pido precio y si tiene descuento o no. 
for i in range(1,cantidad_int+1):                                      
    precio_str = input(f"Ingrese precio del Producto {i}: ")               
    while not precio_str.isdigit() or int(precio_str) == 0:                
        print("Error, ingrese un numero entero positivo")                    
        precio_str = input(f"Ingrese precio del Prodcuto {i}: ")             
    precio_int = int(precio_str)                                        

    #Pregunto si tengo descuento 
    descuento = input("Tiene descuento? S/N: ").strip().lower()         

    #Valido que la respuesta sea s o n
    while descuento != "s" and descuento != "n":                        
        print("Error, ingrese S para si o N para no")                       
        descuento = input("Tiene descuento? S/N: ").strip().lower()        

    #Sumo los detalles de los productos listados
    productos += f"Producto {i} - Precio: {precio_int} - Descuento (S/N): {descuento}\n"  
    #Sumo los precios del bucle for a la var total_sin_descuento
    total_sin_descuento += precio_int
    
    #calculo los precios que Si tienen descuentos
    if descuento == "s":                                                    
        precio_final = precio_int * 0.9                                         
    else:                                                                   
        precio_final = precio_int                                               

   #Sumo la suma de precio_final (si tienen o no descuento) en la var total_con_descuento
    total_con_descuento += precio_final

#Calculo el ahorro total
ahorro_total = total_sin_descuento - total_con_descuento

#Calculo el promedio 
promedio = total_con_descuento / cantidad_int

#Impresion de los resultados
print()
print(f"Cliente: {cliente}")
print(f"Cantidad de productos: {cantidad_int}")
print(productos)
print(f"Total sin descuento: ${total_sin_descuento}")
print(f"Total con descuento: ${total_con_descuento:.2f}")
print(f"Ahorro Total: ${ahorro_total:.2f}")
print(f"Promedio: ${promedio:.2f}")




#===============================================================================
#                       EJERCICIO  2
#===============================================================================
# #Defino credenciales
usuario_correcto = "alumno"
clave_correcta = "python"
intentos = 3


#Permitir 3 intentos para ingresar usuario y clave
for i in range (1,intentos+1):
    usuario = input(f"Intento {i}/3 \nIngrese usuario: ").strip()
    clave = input("Ingrese clave: ").strip()
    if usuario == usuario_correcto and clave == clave_correcta:
        print("Acceso concedido")
        break  
    else:
        print("Acceso denegado")

if usuario == usuario_correcto and clave == clave_correcta:
    acceso = True
else:
    print("Cuenta bloqueada")

print("""Elegir opcion:
    1. Ver estado de inscripción
    2. Cambiar clave
    3. Mostrar mensaje motivacionale
    4. Salir""")
opcion = input("Elegir opcion: ")

while acceso == True:
    while not opcion.isdigit():
        print("Error, ingrese un numero")
        opcion = input("Elegir opcion: ")
    opcion = int(opcion)
    while opcion < 1 or opcion > 4:
            print("Error, fuera de rango")
            opcion = input("Elegir opcion: ")
            while not opcion.isdigit():
                print("Error, ingrese un numero")
                opcion = input("Elegir opcion: ")
            opcion = int(opcion)

    if opcion == 1:
        print("Estado: Inscripto")
        opcion = input("Elegir opcion: ")
    elif opcion == 2:
        nueva_clave = input("Ingresa nueva clave: ")
        while len(nueva_clave) < 6:
            print("Error minimo 6 caracteres")
            nueva_clave = input("Ingresa nueva clave: ")

        confirmacion = input("Ingrese nuevamente su clave: ")
        while confirmacion != nueva_clave:
                print("Error, escriba su clave nuevamente")
                confirmacion = input("Ingrese nuevamente su clave: ")
        print("Nueva clave confirmada")
        opcion = input("Elegir opcion: ")

    elif opcion == 3:
        print("Los pasos pequeños también te acercan a la meta")
        opcion = input("Elegir opcion: ")
    else:
        acceso = False
        print("Saliste del programa")

#===============================================================================
#                       EJERCICIO  3
#===============================================================================
#Definimos variables de dias con turnos vacios
lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

opcion = ""

#variable de operador con validacion de letras
nombre_operador = input("Ingrese el nombre del operador: ")
while not nombre_operador.isalpha():
    print("Ingrese un nombre valido con solo letras")
    nombre_operador = input("Ingrese el nombre del operador: ")

print("""Elegir opcion:
    1. Reservar turno
    2. Cancelar turno (por nombre)
    3. Ver agenda del día
    4. Ver resumen general
    5. Cerrar sistema  """)

#Defino bucle while para el menu de 5 opciones con validacion de digito y dentro del rango 1-5
while opcion != 5: 
    opcion = input("Elegir opcion: ")
    while not opcion.isdigit():
        print("Error, ingrese un numero")
        opcion = input("Elegir opcion: ")
    opcion = int(opcion)
    
    while not (opcion > 0 and opcion < 6):
        print("Error, fuera de rango")
        opcion = input("Elegir opcion (error rango): ")
        while not opcion.isdigit():
            print("Error, ingrese un numero")
            opcion = input("Elegir opcion: (digito dentro de rango)")
        opcion = int(opcion)

            
#===== MENU 1 RESERVAR TURNO ====== 
# Pido al usuario que elija dia de reserva 1 para Lunes o 2 para Martes, valido la opcion ingresada con is digit y si esta dentro del rango           
    if opcion == 1:
        dia_reserva = input("Elegir dia: 1 = Lunes 2 = Martes: ")
        while not dia_reserva.isdigit():
            print("Error, ingrese un numero valido")
            dia_reserva = input("Elegir dia: 1 = Lunes 2 = Martes: ")
        dia_reserva = int(dia_reserva)
        while dia_reserva != 1 and dia_reserva != 2:
            print("Error, fuera de rango")
            dia_reserva = input("Elegir dia: 1 = Lunes 2 = Martes: ")
            while not dia_reserva.isdigit():
                print("Error, ingrese un numero valido")
                dia_reserva = input("Elegir dia: 1 = Lunes 2 = Martes: ")
            dia_reserva = int(dia_reserva)
        
        # Pido nombre de paciente y valido que solo contenga letras
        paciente = input("Ingrese nombre del paciente: ")
        while not paciente.isalpha():
            print("Ingrese un nombre valido con solo letras")
            paciente = input("Ingrese el nombre del paciente: ")

        # Busco el primer turno disponible del dia ingresado y lo reservo con el nombre del paciente, verifico si el paciente ya tiene turno ese dia y en caso de no haber mas turns muestro mensaje de error
        if dia_reserva == 1:
            if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
                    print("Error el paciente ya tiene turno el Lunes")
            else:
                if lunes1 == "":
                        lunes1 = paciente
                        print("Turno reservado en Lunes - Turno 1")
                elif lunes2 == "":
                        lunes2 = paciente
                        print("Turno reservado en Lunes - Turno 2")
                elif lunes3 == "":
                        lunes3 = paciente
                        print("Turno reservado en Lunes - Turno 3")
                elif lunes4 == "":
                        lunes4 = paciente
                        print("Turno reservado en Lunes - Turno 4")
                else:
                        print("No hay turnos disponibles para el Lunes")
                    
        if dia_reserva == 2:
            if paciente == martes1 or paciente == martes2 or paciente == martes3:
                    print("Error el paciente ya tiene turno el Lunes")
            else:
                if martes1 == "":
                        martes1 = paciente
                        print("Turno reservado en Martes - Turno 1")
                elif martes2 == "":
                        martes2 = paciente
                        print("Turno reservado en Martes - Turno 2")
                elif martes3 == "":
                        martes3 = paciente
                        print("Turno reservado en Martes - Turno 3")
                else:
                        print("No hay turnos disponibles para el Martes")

               
#=====MENU 2 CANCELAR TURNO======
#Pido dia a cancelar (1 o 2), valido con is digit y si esta dentro del rango
    elif opcion == 2:
        dia_a_cancelar = input("Elegir dia: 1 = Lunes 2 = Martes: ")
        while not dia_a_cancelar.isdigit():
            print("Error, ingrese un numero valido")
            dia_a_cancelar = input("Elegir dia: 1 = Lunes 2 = Martes: ")
        dia_a_cancelar = int(dia_a_cancelar)
        while dia_a_cancelar != 1 and dia_a_cancelar != 2:
            print("Error, fuera de rango")
            dia_a_cancelar = input("Elegir dia: 1 = Lunes 2 = Martes: ")
            while not dia_a_cancelar.isdigit():
                print("Error, ingrese un numero valido")
                dia_a_cancelar = input("Elegir dia: 1 = Lunes 2 = Martes: ")
            dia_a_cancelar = int(dia_a_cancelar)
        
        #Pido nombre del paciente que tiene el turno y valido si es un nombre con letras
        paciente = input("Ingrese nombre del paciente: ")
        while not paciente.isalpha():
            print("Ingrese un nombre valido con solo letras")
            paciente = input("Ingrese el nombre del paciente: ")

        #Comparo el nombre ingresado con los que ya estan guardados en las variables, en caso de estar se borra el nombre y se deja el turno vacio, en caso de no estar muestro msj de erro
        if dia_a_cancelar == 1: 
            if lunes1 == paciente:
                lunes1 = ""
                print("Lunes Turno 1 Cancelado")
            elif lunes2 == paciente:
                lunes2 = ""
                print("Lunes Turno 2 Cancelado")
            elif lunes3 == paciente:
                lunes3 = ""
                print("Lunes Turno 3 Cancelado")
            elif lunes4 == paciente:
                lunes4 = ""
                print("Lunes Turno 4 Cancelado")
            else:
                print("Error el paciente no tiene turno el Lunes")
        
        if dia_a_cancelar == 2: 
            if martes1 == paciente:
                martes1 = ""
                print("Lunes Turno 1 Cancelado")
            elif martes2 == paciente:
                martes2 = ""
                print("Lunes Turno 2 Cancelado")
            elif martes3 == paciente:
                martes3 = ""
                print("Lunes Turno 3 Cancelado")
            else:
                print("Error el paciente no tiene turno el Martes")


#=====MENU 3 VER AGENDIA DEL DIA=====
#Pido al usuario que ingrese el dia que quiere ver la agenda (1/2) y valido con digit y que sea opcion valida
    elif opcion == 3:
        dia_agenda = input("Elegir dia (1=Lunes, 2=Martes): ")
        while not dia_agenda.isdigit() or (dia_agenda != "1" and dia_agenda != "2"):
            print("Error, ingrese 1 o 2")
            dia_agenda = input("Elegir dia (1=Lunes, 2=Martes): ")

        #Recorro todos los turnos y muestro el valor de las variables, turno vacio o turno reservado con nombre del paciente
        if dia_agenda == "1":
            if lunes1 == "":
                  print("Lunes Turno 1: Vacio")
            else: 
                  print(f"Lunes Turno 1: {lunes1}")

            if lunes2 == "":
                  print("Lunes Turno 2: Vacio")
            else: 
                  print(f"Lunes Turno 2: {lunes2}")

            if lunes3 == "":
                  print("Lunes Turno 3: Vacio")
            else: 
                  print(f"Lunes Turno 3: {lunes3}")

            if lunes4 == "":
                  print("Lunes Turno 4: Vacio")
            else: 
                  print(f"Lunes Turno 4: {lunes4}")
        
        if dia_agenda == "2":
            if martes1 == "":
                  print("Martes Turno 1: Vacio")
            else: 
                  print(f"Martes Turno 1: {martes1}")

            if martes2 == "":
                  print("Martes Turno 2: Vacio")
            else: 
                  print(f"Martes Turno 2: {martes2}")

            if martes3 == "":
                  print("Martes Turno 3: Vacio")
            else: 
                  print(f"Martes Turno 3: {martes3}")

#=====MENU 4 RESUMEN DE TURNOS=====
#Defino 2 variables de lunes y martes  en 0 para luego sumarles los turnos reservados
    elif opcion == 4:
        ocupados_lunes = 0
        ocupados_martes = 0
        if lunes1 != "":
            ocupados_lunes += 1
        if lunes2 != "":
            ocupados_lunes += 1
        if lunes3 != "":
            ocupados_lunes += 1
        if lunes4 != "":
            ocupados_lunes += 1

        if martes1 != "":
            ocupados_martes += 1
        if martes2 != "":
            ocupados_martes += 1
        if martes3 != "":
            ocupados_martes += 1

        #Defino variables de dias disponibles - dias ocupados para mostrar el resultado
        disponibles_lunes =  4 - ocupados_lunes
        disponibles_martes = 3 - ocupados_martes

        print(f"Lunes turnos disponibles: {disponibles_lunes}, turnos ocupados: {ocupados_lunes}")
        print(f"Martes turnos disponibles: {disponibles_martes}, turnos ocupados {ocupados_martes}")

        #Muestro dia que mas turnos tiene o en caso de empate muestro msj correspondiente
        if ocupados_lunes > ocupados_martes:
            print("Dia con mas turnos ocupados: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Dia con mas turnos ocupados: Martes")
        else:
            print("Empate en cantidad de turnos ocupados")

#En caso de elegir opcion 5, se cierra el sistema mostrando el siguiente mensaje
print("Saliste del sistema")


#===============================================================================
#                       EJERCICIO  4
#===============================================================================
#Defino variables del juego con valores segun consigna
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
palabra_clave = "ezequiel"
cerraduras_forzadas = 0
numero = 0

#Pido nombre del agente y valido si solo tiene letras
nombre_agente = input("Ingrese nombre del agente: ")
while not nombre_agente.isalpha():
    print("Error, ingrese solo letras")
    nombre_agente = input("Ingrese nombre del agente: ")

#Defino bucle while para pedir una opcion del menu, mientras se cumplan las condiciones de la consigna
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and alarma == False:
    opcion = input(f"""\nenergia = {energia}
tiempo = {tiempo}
cerraduras abiertas = {cerraduras_abiertas}
alarma = {alarma}
codigo parcial = {codigo_parcial}
Elegir opcion:
1. Forzar cerradura (costo: -20 energía, -2 tiempo)
2. Hackear panel (costo: -10 energía, -3 tiempo)
3. Descansar (costo: +15 energía (máx 100), -1 tiempo; si alarma ON: -10 energía extra)\n""")
    
    #Valido opcion ingresada
    while not opcion.isdigit():
        print("Error, ingrese un numero")
        opcion = input ("Elegir opcion: ")
    while not (opcion > "0" and opcion < "4"):
        print("Error, opcion fuera de rango")
        opcion = input ("Elegir opcion: ")

    #Opcion 1: Forzar cerradura. Abre una cerradura y descuenta 20 energia y 2 tiempo. Creo variable cerradura_forzada para ir sumando las veces que se eligio esta opcion
    #en caso de llegar a 3 se prende la alarma. Si elige abre otra cerradura con otra opcion del menu anterior el contador se reinicia a 0.
    if opcion == "1":
        if energia < 40:    
            print("Hay riesgo de alarma")
            numero = input("Ingrese un numero del 1 al 3: ")
            while numero != "1" and numero != "2" and numero != "3":
                print("Error: ingrese un numero valido")
                numero = input("Ingrese un numero del 1 al 3: ")
            if numero == "3":
                alarma = True

        if alarma == False:
            cerraduras_forzadas += 1
        
            if cerraduras_forzadas == 3:
                print("Alerta de Spam, alarma activada")
                alarma = True
            else:
                cerraduras_abiertas += 1
                print(f"Cerradura abierta, total al momento = {cerraduras_abiertas}")
        energia -= 20
        tiempo -= 2 

   #Opcion 2: Hackear Panel - Defino bucle for de 4 vueltas para agregar 4 letras de una palabra clave definida anteriormente y guardarlas en la variable de codigo_parcial
   #En caso de que el codigo_parcial llegue  al largo de 8 caractares se abre una cerradura. La opcion gasta 20 energia y 3 tiempo y tambienn reincia el contador de cerraduras_forzdas
    if opcion == "2":            
        if len(codigo_parcial) == 0:
            for i in range(4):
                codigo_parcial += palabra_clave[i]
                print(f"{i+1}: {codigo_parcial} ")
        elif len (codigo_parcial) == 4:
            for i in range(4):
                codigo_parcial += palabra_clave[i+4]
                print(f"{i+1}: {codigo_parcial} ")
        if len(codigo_parcial) >= 8:
            cerraduras_abiertas += 1
            cerraduras_forzadas -=1
            print("+ 1 Cerradura abierta")
            codigo_parcial = ""

        energia -= 10
        tiempo -= 3


    #Opcion 2: Descansar - SI energia <= 100 aumento energia + 15, sino descuento 1 tiempo. Esta opcion reinica el contador de cerraduras_forzadas
    if opcion == "3":
        if energia <= 100:
            energia += 15
        tiempo -= 1
        cerraduras_forzadas -= 1

#Cuando se abran 3 cerraduras se obtiene la victoria
if cerraduras_abiertas == 3 and cerraduras_forzadas < 3:
    print("VICTORIA")

#si la energia o el tiem´po es menor a 0 se pierde la partida.
elif energia <= 0 or tiempo <= 0:
    print("DERROTA")

#si la alrma se enciende se pierde la partida automaticamente
if alarma == True:
    print("DERROTA por bloqueo de alarma")



#===============================================================================
#                       EJERCICIO  5
#===============================================================================

print("---BIENVENIDO A LA ARENA---")

#Pido nomnbre del gladiador y valido si es solo letras
nombre_gladiadior = input("Ingrese nombre del gladiador (solo letras): ")
while not nombre_gladiadior.isalpha():
    print("Error: solo se permite letras.")
    nombre_gladiadior = input("Ingrese nombre del gladiador (solo letras): ")
print(f"Nombre del gladiador = {nombre_gladiadior}")

print("===INICIO DEL COMBATE===")

#Defino variables con valores segun consigna
vida_gladiador = 100
vida_enemigo = 100
pociones_vida = 3
daño_base = 15
daño_base_enemigo = 12
turno_gladiador = True

#Si se cumplen las  condiciones se ingresa al bucle para elegir opcion del menu
while turno_gladiador == True and vida_gladiador > 0 and vida_enemigo > 0:
     
    #Muestro vida del jugador y enemigo y pociones restantes
    print(f"{nombre_gladiadior} (HP: {vida_gladiador}) - Enemigo (HP: {vida_enemigo}) - Pociones: {pociones_vida}")

    #Muestro  menu y pido opcion
    opcion = input("""Elegir accion: 
            1. Ataque Pesado 
            2. Ráfaga Veloz
            3. Curar\n""")
    
    #valido opcion ingresada con isdigit
    while not opcion.isdigit():
            print("Error: ingrese una opcion valida")
            opcion = input("""Elegir 1 opcion: 
            1. Ataque Pesado 
            2. Ráfaga Veloz
            3. Curar\n""")

    #valido que este dentro del rango 1-3       
    while not (opcion > "0" and opcion < "4"):
            print("Error: fuera de rango")
            opcion = input("""Elegir 1 opcion: 
            1. Ataque Pesado 
            2. Ráfaga Veloz
            3. Curar\n""")
            
        
    #Opcion 1: si la vida del enmigo es menor a 20, multiplico daño base x 1.5 y lo descuento a la vida del enemigo. Termina turno de jugador
    if opcion == "1":
        if vida_enemigo < 20:
            daño_critico = daño_base * 1.5
            vida_enemigo = vida_enemigo - daño_critico
            print(f"Atacaste al enemigo por {daño_critico} puntos de daño!")
        turno_gladiador = False


    #Opcion 2: Bucle for de 3 vueltas, descuenta 5 de vida al enemigo por cada vuelta luego termina turno de jugadpor    
    if opcion == "2":
        print("Inicias una rafaga de golpes!")
        for i in range(3):
            vida_enemigo = vida_enemigo - 5
            print("Golpe conectado por 5 de daño")
        turno_gladiador = False


    #Opion 3: Si tiene pociones suma 30 de vida al jugador si no muestra mensaje y termina turno de jugador    
    if opcion == "3":
        if pociones_vida > 0:
            vida_gladiador += 30
            pociones_vida -= 1
        else:
            print("No quedan pociones!")
            turno_gladiador = False

    #Turno enemigo, vida jugador - daño enemigo, luego inicia turno jugador de nuevo 
    if vida_enemigo > 0:
         vida_gladiador = vida_gladiador - daño_base_enemigo
         print("¡El enemigo te atacó por 12 puntos de daño!")

    turno_gladiador = True

    print("===NUEVO TURNO===")


#Se muestran mensajes de victoria o derrota segun la vida de jugador y enemigo
if vida_gladiador > 0:
    print(f"¡VICTORIA! {nombre_gladiadior} ha ganado la batalla.")

else:
    print("(DERROTA. Has caído en combate)")