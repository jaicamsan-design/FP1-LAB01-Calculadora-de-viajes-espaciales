respuesta = "s"
while respuesta == "s":
    distancia_km = int(input("Dime una distancia en km..."))  # distancia Tierra - Luna
    velocidad_kmh = int(input("Dime una velocidad en km/h ..."))
    tiempo_horas = distancia_km // velocidad_kmh
    tiempo_dias = tiempo_horas // 24
    print(f"Tardarías {tiempo_dias} días en llegar.")

    respuesta = input("¿Quieres hacer otra simulación? (s/n):").lower()

    while respuesta != "s" and respuesta != "n":
        respuesta = input("Opción no válida. ¿Quieres hacer otra simulación? (s/n):").lower()
print("Programa terminado")
