import random
import time

# Cartas y su daño
cartas = {
    "Caballero": 1,
    "Bandida": 2,
    "Cañón": 2,
    "Flechas": 1,
    "Duende Lanzadardos": 1
}

torres = 3  # Torres en pie

print("¡Bienvenido al Tower Defense de mesa estilo Clash Royale!")
print("Tenés 3 torres. Si las perdés, perdiste el juego.\n")

while torres > 0:
    input("Presioná ENTER para tirar el dado...")

    dado = random.randint(1, 6)
    print(f"\nEl dado cayó en: {dado}")

    # Elegir carta aleatoria
    carta = random.choice(list(cartas.keys()))
    daño = cartas[carta]

    print(f"Usaste la carta: {carta} (daño: {daño})")

    # 4, 5 y 6 representan ataques enemigos
    if dado >= 4:
        print("¡El enemigo te atacó! ¡Perdés una torre!")
        torres -= 1
        print(f"Torres restantes: {torres}\n")
    else:
        print("Atacaste con éxito, no perdiste torres.\n")

    time.sleep(1)

# Cuando pierde las torres
print("Perdiste las 3 torres GAME OVER.")

