#Ejercicio 1 Hola mundo!
print("Hola mundo!")

#Ejercicio 2 Nombre
nombre= input("Escriba su nombre: ")
print(f"Hola {nombre}!")

#Ejercicio 3 Datos personales
nombre2= input("Escriba su nombre: ")
apellido= input("Escriba su apellido: ")
edad= input("Escriba su edad: ")
residencia= input("Escriba su lugar de residencia: ")
print(f"Soy {nombre2} {apellido}, tengo {edad} años y vivo en {residencia}")


#Ejercicio 4 area y perimetro
radio= float(input("Inserte radio de circulo: "))
pi= 3.14
area= pi * radio ** 2
perimetro= pi * radio * 2
print(f"El area del circulo es {area} y el perimetro es {perimetro}")


#Ejercicio 5 Segundos y Horas
segundos= int(input("Ingrese cantidad de segundos: " ))
horas= segundos / 3600
print(f"{segundos} segundos equivalen a {horas} horas")


#Ejercicio 6 tabla de multilplicar
numero= int(input("Ingrese un número: "))
print(f""" 
    {numero} x 1 = {numero * 1}
    {numero} x 2 = {numero * 2}
    {numero} x 3 = {numero * 3}
    {numero} x 4 = {numero * 4}
    {numero} x 5 = {numero * 5}
    {numero} x 6 = {numero * 6}
    {numero} x 7 = {numero * 7}
    {numero} x 8 = {numero * 8}
    {numero} x 9 = {numero * 9}
    {numero} x 10 = {numero * 10}

 """)
      


#Ejercicio 7 Suma, resta, multiplicacion y division
numero2= int(input("Ingrese un número distinto a 0: "))
numero3= int(input("Ingrese otro número distinto a 0: "))
print(f"""
    {numero2} + {numero3} = {numero2 + numero3}
    {numero2} - {numero3} = {numero2 - numero3}
    {numero2} * {numero3} = {numero2 * numero3}
    {numero2} / {numero3} = {numero2 / numero3}
""")



#Ejercicio 8 IMC
altura= float(input("Ingrese su altura en metros: "))
peso= float(input("Ingrese se peso en kg: "))
IMC = peso / (altura ** 2)
print(f"Su Indice de masa corporal es {IMC}")



#Ejercicio 9 Temperatura
celsius= int(input("Ingrese temperatura en Celsius: "))
Fahrenheit= 9/5 * celsius + 32
print(f"El equivalente en grados Fahrenheit es: {Fahrenheit}")



#Ejercicio 10 Promedios
a= int(input("Ingrese un número: "))
b= int(input("Ingrese otro número: "))
c= int(input("Ingrese otro número: "))

promedio= (a+b+c) / 3

print(f"El promedio de los 3 numeros ingresados es: {promedio}")