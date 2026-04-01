#Ejercicio operadores relacionales

print("Dime los dos numeros que quieres comparar \n")

num1 = int(input("Dime el primer numero: "))
num2 = int(input("Dime el segundo numero: "))

print("Los números a comparar son ", num1,  "y", num2)

if num1 != num2:
    print("Son numeros diferentes")
else:
    print("Son iguales")

if num1 > num2:
    print("El primer número es mayor")
elif num1<num1:
    print("El segundo número es mayor")
else:
    print("Son iguales")
    
if num1 >= num2:
    print("El primer número es mayor o igual que el segundo")
else:
    print("El segundo número es mayor que el primero")
