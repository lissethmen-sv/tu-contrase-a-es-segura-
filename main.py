#Utiliza un bucle y la librería random para seleccionar un carácter aleatorio de la variable character y añadirlo a la variable con la contraseña generada (random.choice)
import random

# Caracteres posibles para la contraseña
characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890!@#$%"

# Pedir longitud de la contraseña
length = int(input("Introduce la longitud de la contraseña: "))

# Variable donde se guardará la contraseña
new_password = ""

# Generar contraseña
for i in range(length):
   0 new_password += random.choice(characters)

# Mostrar contraseña
print("Tu nueva contraseña es:", new_password)

# Revisar si la contraseña es segura
if length >= 8:
    print("Tu contraseña es segura 🔒")
else:
    print("Tu contraseña NO es segura ❌")
