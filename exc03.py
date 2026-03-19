notas =[]
qtd_notas = 0
total = 0
media_final = 0

while qtd_notas <= 3:
    notas.append(int(input("Informe suas notas: ")))
    qtd_notas += 1

total = sum(notas)

media_final = total / qtd_notas

print(f"A média de suas notas é: {media_final}")
