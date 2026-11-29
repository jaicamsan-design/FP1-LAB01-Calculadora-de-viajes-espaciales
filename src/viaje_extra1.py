distancia_km = int(input("Dime una distancia:"))
paradas = 0
distancia_recorrida = 0
print(f"Distancia total en km: {distancia_km}")

while distancia_recorrida != distancia_km:
    distancia_recorrida += 150000
    paradas += 1
    print(f"Parada en el km {distancia_recorrida}")

print(f"Total de paradas para repostar: {paradas}")