numeros = []
qtde = int(input("Quer testar quantos números?? "))
for i in range(qtde):
    numero = int(input(f"Digite o {i+1}° número: "))
    numeros.append(numero)
print(f"Numeros digitados: {numeros}")
print(f"Maior número digitado na sua lista: {max(numeros)}")
print(f"Menor número digitado na sua lista: {min(numeros)}")
print(f"A soma dos números digitados na sua lista: {sum(numeros)}")
print(f"Quantos números digitados tem na sua lista: {len(numeros)}")
numeros.sort()
print(f"Números em ordem crescente: {numeros}")
numeros.sort(reverse=True)
print(f"Numeros em ordem decrescente: {numeros}")