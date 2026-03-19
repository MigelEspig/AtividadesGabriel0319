nomes: list[str] = []
for i in range(3):
    nome = str(input(f"Digite o {i+1}° nome: "))
    nomes.append(nome)

nomes.sort()
print("\nOs nomes ordenados ficam desse jeitinho legal: \n",nomes)