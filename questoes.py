#questão 4
pares = []
def filtrar_pares():
    for i in range (10):
        n = int(input(f"digite o {i+1}° numero: "))
    if n % 2 == 0:
        pares.append(n)
print(f"os numeros pares são {pares}")


filtrar_pares()
