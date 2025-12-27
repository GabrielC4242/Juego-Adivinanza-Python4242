


import random


numero_secreto = random.randint(0,101)
cantidad_intentos = 0
cantidad_maxima_intentos = 5
adivinado = False

print("Bienvenido al juego de adivinar el numero secreto")



while not adivinado and cantidad_intentos < cantidad_maxima_intentos:
    entrada = input("Introduce un numero del 1 al 100: ") 
    numero = int(entrada)

    if numero == numero_secreto:
        print("Felicidades adivinaste")
        adivinado = True
    elif numero < numero_secreto:
         print("El numero es mayor al ingresado")
    else:    
          print("El numero es menor al ingresado")
    cantidad_intentos +=1
if not cantidad_intentos < cantidad_maxima_intentos:
    print("Game Over, sorry lad")



