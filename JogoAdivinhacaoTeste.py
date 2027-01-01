# Cumprimentar o mundo
print("Hello World!")
import random

# Criar uma função para gerar um número entre 1 e 20
def jogo_adivinhacao():
    numero_secreto = random.randint(1, 20)
    tentativas = 0
    acertou = False
    
# Pedir um número ao utilizador e mostrar o resultado
    print("Bem-vindo ao Jogo da Adivinhação!")
    print("Estou a pensar num número entre 1 e 20.")

    while not acertou:
        try:
            palpite = int(input("\nQual é o teu palpite? "))
            tentativas += 1

            if palpite < 1 or palpite > 20:
                print("Por favor, escolhe um número entre 1 e 20.")
            elif palpite < numero_secreto:
                print("Demasiado baixo! Tenta um número maior.")
            elif palpite > numero_secreto:
                print("Demasiado alto! Tenta um número menor.")
            else:
                acertou = True
                print(f"Parabéns! Acertaste no número {numero_secreto} em {tentativas} tentativas.")
        except ValueError:
            print("Entrada inválida. Por favor, escreve apenas números inteiros.")

if __name__ == "__main__":
    jogo_adivinhacao()
