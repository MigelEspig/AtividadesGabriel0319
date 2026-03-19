contador = 1
conta_par = 0
num = []

while contador <= 6:
    num.append(int(input("Digite um número: ")))
    contador += 1

for numeros in num:
    if numeros % 2 == 0:
        conta_par += 1

print(f"dentre seus números, tinham {conta_par} números pares!!!")