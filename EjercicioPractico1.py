
print("*****************************")
print("Ejercicio vacaciones por años")
print("***************************** \n")

nombre= input("¿Cómo te llamas? \n")
clave = int(input("¿Cúal es la clave de tu trabajo: \n 1.- Fontanero \n 2.- Panadero \n 3.- Futbolista \n "))
anios = int(input("¿Cúantos años llevas trabajados? "))

if clave == 1 :
    if anios == 1:
        print(nombre, "tienes 6 días de vacaciones ")
    elif anios >= 2 and anios <=6 :
        print(nombre, "tienes 14 dias de vacaciones")
    elif anios >= 7:
        print(nombre, "tienes 20 dias de vacaciones")
    else :
        print("No tienes derecho a vaciones")
        
elif clave == 2 :
    if anios == 1:
        print(nombre, "tienes 7 días de vacaciones")
    elif anios >= 2 and anios <=6 :
        print(nombre, "tienes 15 dias de vacaciones")
    elif anios >= 7:
        print(nombre, "tienes 22 dias de vacaciones")
    else :
        print("No tienes derecho a vaciones")
        
elif clave == 3 :
    if anios == 1:
        print(nombre, "tienes 10 días de vacaciones")
    elif anios >= 2 and anios <=6 :
        print(nombre, "tienes 20 dias de vacaciones")
    elif anios >= 7:
        print(nombre, "tienes 30 dias de vacaciones")
    else :
        print("No tienes derecho a vaciones")
        
else :
    print("La clave no existe")
