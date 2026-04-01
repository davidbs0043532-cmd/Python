#Prueba condicionales 2

print("Calcular el promedio de un alumno")

nombre = input("¿Cómo te llamas? ")

notaMates = int(input("¿Cúal es tu nota en Matemáticas? "))

notaLengua = int(input("¿Cúal es tu nota en Lengua Castellana? "))

notaEducacion = int(input("¿Cúal es tu nota en Educación física? "))

notaPromedio = (notaMates + notaLengua + notaEducacion) /3
notaPromedio = int(notaPromedio)
if notaPromedio < 5 :
    print("Lo siento ", nombre," no has aprobado, tu nota promedio es", notaPromedio)
else :
    print("Has aprobado ",nombre,", enhorabuena! Tu nota promedio es", notaPromedio)
