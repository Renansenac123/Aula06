print("Teste seu Salário\n")
for i in range(1,4):
    print(f"\n\n----Funcionário {i}----")
    nome = input("Nome: ")
    salario = float(input("Slarário: "))
    if salario > 3000:
        desconto = salario * 0.11
    else:
        desconto = salario *0.99
    salariofinal = salario - desconto
    print("\n--Resultado--")
    print(f"Nome: {nome}")
    print(f"Salário: {salario:.2f}")
    print(f"Desconto: {desconto:.2f}")
    print(f"Final: {salariofinal:.2f}")
