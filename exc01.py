palavra = str(input("Digite uma palavra: "))
vogais = ["a","e","i","o","u"]
contador = 0

for letra in palavra:
    for vogal in vogais:
        if(letra == vogal):
            contador += 1

print(f"a palavra {palavra} tem {contador} vogais..")