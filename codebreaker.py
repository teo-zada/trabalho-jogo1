import graphics as gf
import geracodigo as gc


def mostrar_menu(win):
    centro = gf.Point(540, 400)
    path = "./assets/menu.png"
    path2 = "./assets/regras.png"

    imagem_menu = gf.Image(centro, path)
    imagem_menu.draw(win)

    imagem_regras = gf.Image(centro, path2)

    regras = False
    
    while True:
        tecla = win.checkKey()

        if tecla =="space":
            break
        elif tecla =="X" or tecla == "x":
            if regras == False:
                imagem_menu.undraw()
                imagem_regras.draw(win)
                regras = True
            else:
                imagem_regras.undraw()
                imagem_menu.draw(win)
                regras = False

    win.update()
    
    imagem_menu.undraw()

def calcular_placar(linha_tentativa, linha_solucao):
    verdes = 0
    laranjas = 0
    
    sobras_tentativa = []
    sobras_solucao = []

    
    for i in range(3):
        if linha_tentativa[i] == linha_solucao[i]:
            verdes += 1
        else:
            sobras_tentativa.append(linha_tentativa[i])
            sobras_solucao.append(linha_solucao[i])

    
    for num in sobras_tentativa:
        if num in sobras_solucao:
            laranjas += 1
            sobras_solucao.remove(num)

    return verdes, laranjas

def atualizar_imagem(janela, imagem_antiga, numero, x, y):
    if imagem_antiga is not None:
        imagem_antiga.undraw()

    path = (f"./assets/resized_{numero}.png")
    nova_imagem = gf.Image(gf.Point(x, y), path)
    nova_imagem.draw(janela)

    return nova_imagem

solucao = gc.gerador_de_codigo()
#print(f"{solucao[0]}\n{solucao[1]}\n{solucao[2]}")

win = gf.GraphWin("Codebreaker", 1080, 800)

mostrar_menu(win)

centro = gf.Point(540, 400)
fundo = gf.Image(centro, "./assets/resized_fundo.png")
fundo.draw(win)





# Desenhos na tela
enviar = gf.Rectangle(gf.Point(603, 520), gf.Point(842, 590))
enviar.setFill("white")
enviar.setOutline("black")
enviar.setWidth(2)
enviar.draw(win)

label_enviar = gf.Text(gf.Point(720, 555), "ENVIAR")
label_enviar.setSize(15)
label_enviar.setStyle("bold")
label_enviar.draw(win)

#GUARDAR HISTÓRICO EM IMAGENS 
historico_imgs = [] 

def desenhar_historico(janela, tentativa_num, lista_numeros, solucao_real):
    pulo_vertical = 198
    ajuste_x = 39
    ajuste_y = 27
    spacing_x = 61
    spacing_y = 53
    
    if tentativa_num < 4:
        base_x = ajuste_x
        base_y = ajuste_y + (tentativa_num * pulo_vertical) 
    else:
        base_x = ajuste_x + 254
        base_y = ajuste_y + ((tentativa_num - 4) * pulo_vertical)

    for linha in range(3):
        for coluna in range(3):
            numero = lista_numeros[linha][coluna]
            
            if numero == solucao_real[linha][coluna]:
                path = f"./assets/mini_verde_{numero}.png"
            else:
                path = f"./assets/mini_resized_{numero}.png"
            
            
            x_pos = base_x + (coluna * spacing_x)
            y_pos = base_y + (linha * spacing_y)
            
            
            mini_img = gf.Image(gf.Point(x_pos, y_pos), path)
            mini_img.draw(janela)
            historico_imgs.append(mini_img)
            

        
        verdes, laranjas = calcular_placar(lista_numeros[linha], solucao_real[linha])
        
        x_feedback = base_x + 200 
        y_feedback = base_y + (linha * spacing_y)

        if laranjas > 0:
            offset_y = 10 if verdes > 0 else 0 
            txt_l = gf.Text(gf.Point(x_feedback, y_feedback + offset_y), str(laranjas))
            txt_l.setSize(18)
            txt_l.setStyle("bold")
            txt_l.setTextColor("orange")
            txt_l.draw(janela)
            historico_imgs.append(txt_l)


        verdes, laranjas = calcular_placar(lista_numeros[linha], solucao_real[linha])
        
        x_feedback = base_x + 200 
        y_feedback = base_y + (linha * spacing_y)
        

        if verdes > 0:
            txt_v = gf.Text(gf.Point(x_feedback, y_feedback - 10), str(verdes))
            txt_v.setSize(18)
            txt_v.setStyle("bold")
            txt_v.setTextColor("green")
            txt_v.draw(janela)
            historico_imgs.append(txt_v)

        if laranjas > 0:
            offset_y = 10 if verdes > 0 else 0 
            txt_l = gf.Text(gf.Point(x_feedback, y_feedback + offset_y), str(laranjas))
            txt_l.setSize(18)
            txt_l.setStyle("bold")
            txt_l.setTextColor("orange")
            txt_l.draw(janela)
            historico_imgs.append(txt_l)

n1=n2=n3=n4=n5=n6=n7=n8=n9 = 1
img1=img2=img3=img4=img5=img6=img7=img8=img9 = None

y1 = 185; y2 = 294; y3 = 406
x1 = 615; x2 = 738; x3 = 854

img1 = atualizar_imagem(win, img1, n1, x1, y1)
img2 = atualizar_imagem(win, img2, n2, x2, y1)
img3 = atualizar_imagem(win, img3, n3, x3, y1)
img4 = atualizar_imagem(win, img4, n4, x1, y2)
img5 = atualizar_imagem(win, img5, n5, x2, y2)
img6 = atualizar_imagem(win, img6, n6, x3, y2)
img7 = atualizar_imagem(win, img7, n7, x1, y3)
img8 = atualizar_imagem(win, img8, n8, x2, y3)
img9 = atualizar_imagem(win, img9, n9, x3, y3)


'''
# Reset inicial de nu   meros
n1 = 1
n2 = 1
n3 = 1
n4 = 1
n5 = 1
n6 = 1
n7 = 1
n8 = 1
n9 = 1
'''

c1 = 0
c2 = 0
c3 = 0
l1 = 0
l2 = 0
l3 = 0

cont = 0
fecha = False
while not fecha:
    while cont < 8:
        click = win.getMouse()
        if click is not None:
            centroX = click.getX()
            centroY = click.getY()
            #print (f"cliquei em: x= {centroX} y= {centroY}")

        centroX = click.getX()
        centroY = click.getY()
        

    #LINHA 1
        if (centroX > 560 and centroX < 670) and (centroY > 136 and centroY < 235):
            n1 = gc.muda_numero(n1)
            img1 = atualizar_imagem(win, img1, n1, x1, y1)
            
        if (centroX > 682 and centroX < 794) and (centroY > 136 and centroY < 235):
            n2 = gc.muda_numero(n2)
            img2 = atualizar_imagem(win, img2, n2, x2, y1)
            
        if (centroX > 804 and centroX < 905) and (centroY > 136 and centroY < 235):
            n3 = gc.muda_numero(n3)
            img3 = atualizar_imagem(win,img3,n3,x3, y1)
            
    #LINHA 2
        if (centroX > 560 and centroX < 670) and (centroY > 248 and centroY < 340):
            n4 = gc.muda_numero(n4)
            img4 = atualizar_imagem(win,img4,n4,x1, y2)
           
        if (centroX > 682 and centroX < 794) and (centroY > 248 and centroY < 340):
            n5 = gc.muda_numero(n5)
            img5 = atualizar_imagem(win,img5,n5,x2, y2)
            
        if (centroX > 804 and centroX < 905) and (centroY > 248 and centroY < 340):
            n6 = gc.muda_numero(n6)
            img6 = atualizar_imagem(win,img6,n6,x3, y2)
            
    #LINHA 3    
        if (centroX > 560 and centroX < 670) and (centroY > 354 and centroY < 458):
            n7 = gc.muda_numero(n7)
            img7 = atualizar_imagem(win,img7,n7,x1, y3)
            
        if (centroX > 682 and centroX < 794) and (centroY > 354 and centroY < 458):
            n8 = gc.muda_numero(n8)
            img8 = atualizar_imagem(win,img8,n8,x2, y3)
            
        if (centroX > 804 and centroX < 905) and (centroY > 354 and centroY < 458):
            n9 = gc.muda_numero(n9)
            img9 = atualizar_imagem(win,img9,n9,x3, y3)
        

        if (centroX > 623 and centroX < 842) and (centroY > 520 and centroY < 590):
            codigo_formatado = [[n1, n2, n3], [n4, n5, n6], [n7, n8, n9]]
            if codigo_formatado == solucao:
                print("Ganhou!!")
                desenhar_historico(win, cont, codigo_formatado, solucao)

                centro_vitoria = gf.Point(540, 400) 
                    
                img_vitoria = gf.Image(centro_vitoria, "./assets/ganhou.png")
                img_vitoria.draw(win)
                historico_imgs.append(img_vitoria)

                cont = 8
                break

            elif cont < 7:
                desenhar_historico(win, cont, codigo_formatado, solucao)
                cont += 1
                print(f"Errou!\nVocê tem {8 - cont} tentativas sobrando")
                

            else:
                desenhar_historico(win, cont, codigo_formatado, solucao)
                cont += 1
                print("Errou!\nAcabaram suas tentativas.")

        tecla = win.checkKey()


        

        if tecla == "s":
            print(f"[{n1},{n2},{n3}]\n[{n4},{n5},{n6}]\n[{n7},{n8},{n9}]")
    

 
        if tecla == "Escape":
            fecha = True
            break

    while cont >= 8 and not fecha:
            tecla = win.checkKey()

            win.update()

            if tecla == "r" or tecla == "R":

                n1=n2=n3=n4=n5=n6=n7=n8=n9 = 1
                cont = 0 
                
                img1 = atualizar_imagem(win, img1, n1, x1, y1)
                img2 = atualizar_imagem(win, img2, n2, x2, y1)
                img3 = atualizar_imagem(win, img3, n3, x3, y1)
                img4 = atualizar_imagem(win, img4, n4, x1, y2)
                img5 = atualizar_imagem(win, img5, n5, x2, y2)
                img6 = atualizar_imagem(win, img6, n6, x3, y2)
                img7 = atualizar_imagem(win, img7, n7, x1, y3)
                img8 = atualizar_imagem(win, img8, n8, x2, y3)
                img9 = atualizar_imagem(win, img9, n9, x3, y3)
                
                for img_h in historico_imgs:
                    img_h.undraw()
                historico_imgs = []
                
                solucao = gc.gerador_de_codigo()
                print(f"Nova Solução: {solucao}")
            
       
    

win.close()

