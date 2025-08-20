import random 
import string 

def gerar_senha():     
    tamanho = int(input("Digite o tamanho da senha: "))
    usar_maiusculas = input("Incluir letras maiúsculas? (s/n): ").lower() == "s"
    usar_minusculas = input("Incluir letras minúsculas? (s/n): ").lower() == "s"
    usar_numeros    = input("Incluir números? (s/n): ").lower() == "s"
    usar_simbolos   = input("Incluir símbolos? (s/n): ").lower() == "s"

    caracteres = ""
    
    if usar_maiusculas:
        caracteres += string.ascii_uppercase # que sao todas as letras maiusculas de A/Z

    if usar_minusculas:
        caracteres += string.ascii_lowercase # sao todas as letras minusculuas de a/z

    if usar_numeros:
        caracteres += string.digits # sao os numeros de 0 a 9

    if usar_simbolos:
        caracteres += string.punctuation # sao os caracteres especiais


    # esse codigo gera uma senha com uma quantidade de caracteres pre definida(tamanho), onde cada caractere e escolhido aleatoriamente de acordo com a variavel caracteres(q armazena todas as letras e numero e simbolos possiveis para usar) e junta tudo numa string so
    senha = "".join(random.choice(caracteres) for _ in range(tamanho)) # aqui to usando _ pq eu n preciso do valor da variavel do loop so quero repetir algo X vezes
    return senha                                                       # o range(tamanho) gera uma sequencia de 0 ate tamanho - 1


senha_gerada = gerar_senha()
print("Senha gerada:", senha_gerada)