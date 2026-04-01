# Ejercicio 1
edad= int(input("Ingrese su edad: "))
if edad > 18:
    print("Es mayor de edad")


#Ejercicio 2
nota= int(input("Ingrese su nota: "))
if nota >= 6:
    print("Aprobado")
else:
    print("Desaprobado")

#Ejercicio 3
numero_par= int(input("Ingrese un número par: "))
if numero_par % 2 == 0:
    print("Es par")
else:
    print("Es impar")


#Ejercicio 4
categoria_edad= int(input("Ingrese su edad: "))
if categoria_edad < 12:
    print("Niño/a")
elif categoria_edad >= 12 and categoria_edad < 18:
    print("Adolescente")
elif categoria_edad >= 18 and categoria_edad < 30:
    print("Adulto/a joven")
elif categoria_edad >= 30:
    print("Adulto/a")


#Ejercicio 5
contraseña=  input("Ingrese contraseña: ")
if len(contraseña) >= 8 and len(contraseña) <=14:
    print("Ha ingresado una contraseña correcta")
else:
    print("Por favor, ingrese una contraseña de entre 8 y 14 caracteres")


#Ejercicio 6
consumo_electrico= int(input("Ingrese su consumo electrico en kWH: "))
if consumo_electrico < 150:
    print("Consumo bajo")
elif consumo_electrico >= 150 and consumo_electrico <= 300:
    print("Consumo medio")
elif consumo_electrico >= 300 and consumo_electrico <=500:
    print("Consumo alto")
elif consumo_electrico > 500:
    print("Considere medidas de ahorro energetico")

#Ejercicio 7
frase= (input("Ingrese una palabra o una frase: "))
if frase[-1] in "aeiou":
    print(f"{frase}!")
else:
    print(frase)

#Ejercicio 8
nombre_usuario= input("Escriba su nombre de usuario: ")
opcion_nombre= int(input("Ingrese la opcion 1, 2 o 3: "))

if opcion_nombre == 1:
    print(nombre_usuario.upper())
elif opcion_nombre == 2:
    print(nombre_usuario.lower())
elif opcion_nombre == 3:
    print(nombre_usuario.title())
else:
    pass



#Ejercicio 9
magnitud= float(input("Ingrese la magnitud del terremoto: "))
if magnitud < 3:
    print("\"Muy leve\" (imperceptible).")
elif magnitud >= 3 and magnitud < 4:
    print("\"Leve\" (ligeramente perceptible).")
elif magnitud >= 4 and magnitud < 5:
    print("\"Moderado\" (sentido por personas, pero generalmente no causa daños). ")
elif magnitud >= 5 and magnitud < 6:
    print("\"Fuerte\" (puede causar daños en estructuras débiles). ")
elif magnitud >= 6 and magnitud < 7:
    print("\"Muy Fuerte\" (puede causar daños significativos). ")
elif magnitud >= 7:
    print("\"Extremo\" (puede causar graves daños a gran escala). ")


#Ejercicio 10
hemisferio= input("En que hemisferio se encuentra? N/S: ").upper()
mes= int(input("Que mes del año es (1/12): "))
dia= int(input("Que día es? (1/31): "))



if (mes == 12 and dia >= 21) or (mes < 3) or (mes == 3 and dia <=20):
    if hemisferio == "N":
        print("Invierno")
    else:
        print("Verano")

elif (mes == 3 and dia >= 21) or (mes < 6 and mes > 3) or (mes == 6 and dia <=20):
    if hemisferio == "N":
        print("Primavera")
    else:
        print("Otoño")

elif (mes == 6 and dia >= 21) or (mes < 9 and mes > 6) or (mes == 9 and dia <=20):
    if hemisferio == "N":
        print("Verano")
    else:
        print("Invierno")


elif  (mes == 9 and dia >= 21) or (mes < 12 and mes > 9) or (mes == 12 and dia <=20):
    if hemisferio == "N":
        print("Otoño")
    else:
        print("Primavera")

