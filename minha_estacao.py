from veiculo import Veiculo, Carro, Moto

v1 = Carro("civic", "Honda", 2024, 4)
v2 = Moto("Cruze", "Chevrolet", 2022, 160)
v3 = Carro("G63", "Mercedes", 2025, 4)

garagem = [v1, v2, v3]


for v in garagem:
    print(v.descrever())

# Contar quantos são carros e motos
carros = [v for v in garagem if isinstance(v, Carro)]
motos = [v for v in garagem if isinstance(v, Moto)]

print(f"Carros: {len(carros)} | Motos: {len(motos)}")