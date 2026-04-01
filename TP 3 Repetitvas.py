#Ejercicio 1 
for i in range (101):
    print (i)

#Ejerccio 2
numero= int(input("Ingrese un numero entero: "))
digitos= len(str(numero))
print(f"El numero {numero} tiene {digitos} digitos")


#Ejercicio 3
valor1 = int(input("Ingrese el primer valor : "))
valor2 = int(input("Ingrese el segundo valor : "))

if valor1 < valor2:
    inicio = valor1 + 1
    fin = valor2
else:
    inicio = valor2 + 1
    fin = valor1

suma = 0
for numero in range(inicio, fin):
    suma = suma+numero
suma = sum(range(inicio, fin))

print(f"La suma de los números entre {valor1} y {valor2}, excluyéndolos, es: {suma}")


#ejercicio 4
suma_total= 0
print("Ingresa numeros enteros para sumarlos. Ingrese 0 para finalizar la suma.")

while True:
    numero= int(input("Ingresa un numero: "))
    if numero == 0:
        break
    suma_total = suma_total + numero
print(f"La suma total es: {suma_total}")


#Ejercicio 5
import random

numero_secreto = random.randint(0, 9)

intentos = 0
acertado = False

while not acertado:
    intento = int(input("Adivina el número (0 a 9): "))
    intentos = intentos + 1

    if intento == numero_secreto:
        acertado = True
    else:
        print("Incorrecto, intenta de nuevo")

print(f"Correcto! El número era {numero_secreto}")
print(f"Lo lograste en {intentos} intentos")



#Ejercicio 6
print("Contador decreciente 100 a 0: ")
for numero_pares in range(100, -1, -2):
    print(numero_pares)

#Ejercicio 7
numero = int(input("Ingresa un número entero positivo: "))

suma = 0

for i in range(numero + 1):
    suma = suma + i

print(f"La suma de los números entre 0 y {numero} es: {suma}")


#Ejercicio 8
cantidad_max = 4
pares = 0
impares = 0
positivos = 0
negativos = 0
print(f"Ingresa {cantidad_max} numeros: ")

for i in range(cantidad_max):
    numero=int(input(f"Ingrese el numero {i + 1}: "))

    if numero > 0:
        positivos = positivos + 1
    elif numero < 0:
        negativos = negativos + 1

    if numero % 2 == 0:
        pares = pares + 1
    else:
        impares = impares + 1

print(f"Pares = {pares}")
print(f"Impares = {impares}")
print(f"Positivos = {positivos}")
print(f"Negativos = {negativos}")


#ejercicio 9:
cantidad_max= 4
suma = 0
print(F"Ingrese {cantidad_max} numeros:")

for i in range(cantidad_max):
    numero = int(input(f"Ingrese el numero {i+1}: "))
    suma= suma + numero

promedio = suma / cantidad_max
print(f"EL proemdio de los {cantidad_max} numeros es: {promedio}")

#Ejercico 10:
numero = int(input("ingrese un numero: "))

numero_invertido = 0
while numero > 0:
    digito = numero % 10
    numero_invertido = numero_invertido * 10 + digito
    numero = numero // 10
print(f"Numero invertido: {numero_invertido}")
