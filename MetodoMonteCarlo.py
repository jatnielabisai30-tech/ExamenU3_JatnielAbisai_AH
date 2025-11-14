import random
n = int(input("¿Cuántos puntos deseas generar? "))
suma = 0
for i in range(n):
    x = random.random() 
    fx = x**2             
    suma += fx
integral_aprox = suma / n  
print("Aproximación de la integral:", integral_aprox)
