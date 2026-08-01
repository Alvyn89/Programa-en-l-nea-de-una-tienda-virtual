import json

datos={"Usuario":"Ana","Nivel": 5,"Puntos": 1000}

try:
    with open("progresos.json","w") as archivo:
        json.dump(datos,archivo)
        print("Datos")