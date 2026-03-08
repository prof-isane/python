print('Olá, mundo!')
print("🧠 JOGO: O COMPUTADOR VAI TENTAR ADIVINHAR SEU NÚMERO!")
print("Pense em um número entre 1 e 100.\n")

menor = 1
maior = 100
tentativas = 0

while True:
    palpite = (menor + maior) // 2
    tentativas += 1
   
    print(f"Meu palpite é: {palpite}")
    resposta = input("Seu número é (m)aior, (n)menor ou (c)orreto? ").lower()
   
    if resposta == "c":
        print(f"\n🎉 Acertei em {tentativas} tentativas!")
        break
   
    elif resposta == "m":
        menor = palpite + 1
   
    elif resposta == "n":
        maior = palpite - 1
   
    else:
        print("Resposta inválida! Use m, n ou c.")
