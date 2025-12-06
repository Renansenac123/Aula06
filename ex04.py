numeros = []
qtde = int(input("Quer testar quantos Números? "))
for i in range(qtde):
    numero = int(input(f"Digite o {i+1}º número: "))
    numeros.append(numero)
print(f"\nNúmeros Digitados: {numeros}")
print(f"Maior Número digitado na lista: {max(numeros)}")
print(f"Menor Número digitado na lista: {min(numeros)}")
print(f"Soma Número digitado na lista: {sum(numeros)}")
print(f"Quantidade de Número dentro na lista: {len(numeros)}")
numeros.sort() # Ordenar em Crescente 
print(f"Número em ordem crescente na lista: {numeros}")
numeros.sort(reverse=True) # Ordenar em decrescente
print(f"Número em ordem crescente na lista: {numeros}")
