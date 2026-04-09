import time
import random

NUM_DATOS = 100000

# Generar UNA sola lista base
datos = [random.randint(50, 500) for _ in range(NUM_DATOS)]

# ==============================
# 1. LISTA TRADICIONAL
# ==============================
inicio = time.time()

total = 0
for valor in datos:
    total += valor * 1.10

fin = time.time()

print("=== LISTA TRADICIONAL ===")
print("Total:", total)
print("Tiempo:", fin - inicio)


# ==============================
# 2. LIST COMPREHENSION
# ==============================
inicio = time.time()

total = sum([valor * 1.10 for valor in datos])

fin = time.time()

print("\n=== LIST COMPREHENSION ===")
print("Total:", total)
print("Tiempo:", fin - inicio)


# ==============================
# 3. GENERADOR
# ==============================
inicio = time.time()

total = sum(valor * 1.10 for valor in datos)

fin = time.time()

print("\n=== GENERADOR ===")
print("Total:", total)
print("Tiempo:", fin - inicio)