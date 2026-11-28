edad = int(input("Dime una edad:"))
while edad <= 0:
    print("Edad no válida")
    edad = int(input("Dime otra edad que sea válida:"))

nivel_físico = int(input("Dime un nivel físico del 1 al 10:"))
while nivel_físico < 1 or nivel_físico > 10:
    print("Nivel físico no válido")
    nivel_físico = int(input("Dime un nivel físico del 1 al 10:"))

if edad < 18:
    print("Debe ser mayor de edad")

elif nivel_físico < 5:
    print("Debes estar en mejor forma")

else:
    print("¡Listo para despegar!")
