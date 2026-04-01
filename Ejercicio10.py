#Prueba condicionales anidadas

print("=========")
print("Conversor")
print("========= \n")

print("Menu de opciones: \n")

print("Presiona 1 para convertir de número a palabra. ")
print("Presiona 2 para convertir de palabra a número. ")

num = int(input("Dime la opcion que quieres: "))

if num==1:
    print("Conversor de número a palabra")
    numCon= int(input("¿Cúal es el número que quieres convertir? "))
    if numCon == 1:
        print("El numero es el 'uno'")
    elif numCon == 2:
        print("El numero es el 'dos'")
    elif numCon == 3:
        print("El numero es el 'tres'")
    else :
        print("No es un numero registrado")
        
elif num==2:
    print("Conversor de palabra a numero")   
    palabraCon = input("¿Cúal es es  la palabra que quieres convertir en número? ")
    palabraCon = palabraCon.lower()
    if palabraCon == "uno":
        print("El numero es el '1'")
    elif palabraCon == "dos":
        print("El numero es el '2'")
    elif palabraCon == "tres":
        print("El numero es el '3'")
    else :
        print("No es un numero registrado")
        
else:
    print("No es una opción disponible")

print("Fin")
