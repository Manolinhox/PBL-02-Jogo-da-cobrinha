'''
Autor: Felipe Vieira Aquino
Componente Curricular: Algoritmos I
Concluido em: 13/10/2025
Declaro que este código foi elaborado por mim de forma individual e não contém nenhum
trecho de código de outro colega ou de outro autor, tais como provindos de livros e
apostilas, e páginas ou documentos eletrônicos da Internet. Qualquer trecho de código
de outra autoria que não a minha está destacado com uma citação para o autor e a fonte
do código, e estou ciente que estes trechos não serão considerados para fins de avaliação.'''

#bibliotecas
import random
import keyboard
import time
import os
import platform

#funções
def limpar_tela():
    if platform.system() == "Windows":
        os.system("cls")
    else:
        os.system("clear") 

def movimentos(x):
    if x == "w":
        return [-1, 0]
    elif x == "a":
        return [0, -1]
    elif x == "s":
        return [1, 0]
    else:
        return [0, 1]

def contar_frutas_O():
    global matriz 
    contador = 0 
    for linha in matriz:
        for elemento in linha:
            if elemento == "O":
                contador += 1
    return contador
    
def recolocar_frutas_O():
    global matriz
    indice_min = 1
    indice_max = len(matriz) - 2   
    linha = random.randint(indice_min, indice_max)
    coluna = random.randint(indice_min, indice_max)
    while matriz[linha][coluna] != "":
        linha = random.randint(indice_min, indice_max)
        coluna = random.randint(indice_min, indice_max)
    matriz[linha][coluna] = "O"

    return matriz


def gerenciador_de_frutas_O():
    global matriz 
    frutas_atuais = contar_frutas_O()
    frutas_faltando = 5 - frutas_atuais
    for _ in range(frutas_faltando):
        recolocar_frutas_O()
    
    return matriz

def contar_frutas_X():
    global matriz 
    contador_X = 0 
    for linha in matriz:
        for elemento in linha:
            if elemento == "X":
                contador_X += 1

    return contador_X
    
def recolocar_frutas_X():
    global matriz
    indice_min = 1
    indice_max = len(matriz) - 2 
    linha = random.randint(indice_min, indice_max)
    coluna = random.randint(indice_min, indice_max)
    while matriz[linha][coluna] != "":
        linha = random.randint(indice_min, indice_max)
        coluna = random.randint(indice_min, indice_max)
    matriz[linha][coluna] = "X"

    return matriz

def gerenciador_de_frutas_X():
    global matriz 
    frutas_atuais = contar_frutas_X()
    frutas_faltando = 5 - frutas_atuais
    for _ in range(frutas_faltando):
        recolocar_frutas_X()

    return matriz

#Condição de vitória 
def vitória ():
    for linha in matriz:
        for elemento in linha:
            if elemento == "":
                return False
    return True

print("comandos para controlar a cobrinha = W/A/S/D")
time.sleep(3)

contador_jogadas=0
contador_espaços=False
pontos=0
#Matriz (tabuleiro)
matriz=[]
for linha in range (17):
    linha=[]
    for coluna in range (17):
        coluna=""
        linha.append(coluna)
    matriz.append(linha)

#Bordas
for coluna in range (17):
    matriz[0][coluna]="@"
for coluna in range (17):
    matriz[16][coluna]="@"
for linha in range (17):
    matriz[linha][0]="@"
for linha in range (17):
    matriz[linha][16]="@"

#inserindo cobrinha
matriz[1][1]="*"
matriz[1][2]="#"
cobra=[[1,2],[1,1]]


#Simbolos dos frutos
#Simbolo x
for _ in range(5):
    linha = random.randint(1, 15)
    coluna = random.randint(1, 15)
# garante que não sobrescreve outro símbolo
    while matriz[linha][coluna] != "":
        linha = random.randint(1, 15)
        coluna = random.randint(1, 15)
    matriz[linha][coluna] = "X"

#SIMBOLO O
for _ in range(5):
    linha = random.randint(1, 15)
    coluna = random.randint(1, 15)
    while matriz[linha][coluna] != "":
        linha = random.randint(1, 15)
        coluna = random.randint(1, 15)
    matriz[linha][coluna] = "O"

#printando a matriz 
for linha in matriz:
    linha_formatada = [f"{elemento:^3}" for elemento in linha]
    print(" | ".join(linha_formatada))

direção="d"

TEMPO_POR_MOVIMENTO = 0.3 
proximo_movimento_tempo = time.time() + TEMPO_POR_MOVIMENTO 

while cobra:#while COM cauda
    
    direcao_antiga=direção
    #Movimentação da cobra
    if keyboard.is_pressed("w"):
        direção = "w"
        
    elif keyboard.is_pressed("a"):
        direção = "a"
        
    elif keyboard.is_pressed("s"):
        direção = "s"
       
    elif keyboard.is_pressed("d"):
        direção="d"
        
    # Impede o movimento imediato para a direção oposta
    if (direcao_antiga == "d" and direção == "a") or \
       (direcao_antiga == "a" and direção == "d") or \
       (direcao_antiga == "w" and direção == "s") or \
       (direcao_antiga == "s" and direção == "w"):
        direção = direcao_antiga

    #contador de jogadas
    if (direcao_antiga == "d" and direção != "d") or \
       (direcao_antiga == "a" and direção != "a") or \
       (direcao_antiga == "w" and direção != "w") or \
       (direcao_antiga == "s" and direção != "s"):
        contador_jogadas+=1

    agora=time.time()
    if agora < proximo_movimento_tempo:
        continue

    proximo_movimento_tempo = agora + TEMPO_POR_MOVIMENTO 


    #Redesenha a matriz
    for linha in range(17):
        for coluna in range(17):
            if matriz[linha][coluna] not in ["X","O"]:
                matriz[linha][coluna] = ""
                
    #Bordas
    for coluna in range (17):
        matriz[0][coluna]="@"
    for coluna in range (17):
        matriz[16][coluna]="@"
    for linha in range (17):
        matriz[linha][0]="@"
    for linha in range (17):
        matriz[linha][16]="@"

    #FIFO
    nova_posição = movimentos(direção)
    movimento_cobra = [cobra[0][0] + nova_posição[0], cobra[0][1] + nova_posição[1]]

    # move a cobra
    cobra.insert(0, movimento_cobra)
    cobra.pop()

    #colisão com o corpo
    if movimento_cobra in cobra[1:]: 
        print("Game Over!")
        break

    linha_cabeça = cobra[0][0]
    coluna_cabeça = cobra[0][1]

    #colisão com a borda
    if linha_cabeça == 0 or linha_cabeça == 16 or coluna_cabeça == 0 or coluna_cabeça == 16:
        if len(cobra)==2:
            print("Game over!")
            break
        
        if len(cobra)>2: 
            cobra.pop() 
            pontos -= 1 


            if len(cobra) == 1:
                print("Game over!")
                break  
        # empurra a cabeça de volta pra dentro do tabuleiro 
        if linha_cabeça == 0:   
            cobra[0][0] = 1
        elif linha_cabeça == 16:
            cobra[0][0] = 15
        elif coluna_cabeça == 0:
            cobra[0][1] = 1
        elif coluna_cabeça == 16:
            cobra[0][1] = 15

    #COMER FRUTAS O
    if matriz[movimento_cobra[0]][movimento_cobra[1]] == "O":
        cobra.append(cobra[-1][:])
        pontos+=1
    #Comer frutas x
    if matriz[movimento_cobra[0]][movimento_cobra[1]] == "X" :
        if len(cobra)==2:
            print("Game over!")
            break
        if len(cobra)>2:
            cobra.pop()
            cobra.pop()
            pontos-=1

            if len(cobra) == 1: 
                print("Game over!")
                break
    
    #vitória
    if vitória() == True:
        print("Prabens,Você ganhou")

    #redesenha cobra
    #cabeça
    matriz[cobra[0][0]][cobra[0][1]] = "#" 
    #corpo
    for parte in cobra[1:]:
        matriz[parte[0]][parte[1]] = "*"   
        
    gerenciador_de_frutas_O()
    gerenciador_de_frutas_X()

    limpar_tela()
    for linha in matriz:
        linha_formatada = [f"{elemento:^3}" if elemento != "" else "   " for elemento in linha]
        print(" | ".join(linha_formatada))

    print(f"Pontuação:{pontos}")
    
print(f"Número de jogadas:{contador_jogadas}")





















     
     


     
    







    

    






   
