numero_secreto = 37  

print("=== Jogo da Adivinhação ===")
print("Tente adivinhar o número secreto! Você tem 5 tentativas.")


for tentativa in range(1, 6):
    palpite = int(input(f"Tentativa {tentativa}: Digite um número: "))
    
    if palpite == numero_secreto:
        print("Parabéns! Você acertou o número secreto!")
        break
    elif palpite > numero_secreto:
        print("Dica: o número secreto é menor que", palpite)
    else:
        print("Dica: o número secreto é maior que", palpite)

    if tentativa == 5:
        print("Você perdeu! O número secreto era", numero_secreto)
