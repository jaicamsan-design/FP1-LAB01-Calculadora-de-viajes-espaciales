distancia_km = int(input("Dime una distancia en km..."))  # distancia Tierra - Luna
velocidad_kmh = int(input("Dime una velocidad en km/h ..."))

km_por_semanas = velocidad_kmh * 168
tiempo_semanas = distancia_km // km_por_semanas

km_restantes = distancia_km % km_por_semanas

resto_dias = (km_restantes / velocidad_kmh) // 24

print(f"Tardarías {tiempo_semanas} semanas y {resto_dias} días en llegar.")