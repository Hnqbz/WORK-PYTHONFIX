letra = input("Digite uma letra: ").lower()  

if letra in ["a", "e", "i", "o", "u"]:
    print("É uma vogal.")
elif letra.isalpha() and len(letra) == 1:  
    print("É uma consoante.")
else:
    print("Entrada inválida, digite apenas uma letra.")