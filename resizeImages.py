from PIL import Image as PilImage
import os

def preparar_imagens():
    largura = 110
    altura = 99

    for i in range(1,10):

        caminho_origem = (f'assets/{i}.png')
        caminho_destino = (f'assets/resized_{i}.png')
        try:
            if os.path.exists(caminho_origem):
                img = PilImage.open (caminho_origem)
                img_resize = img.resize((largura, altura), PilImage.Resampling.LANCZOS)
                img_resize.save(caminho_destino)
                print (f"Image {i} resized")
            else:
                print (f"Image {i} not found")
            
        except Exception as e:
            print (f"Erro na imagem {i}: {e}")

preparar_imagens()

def preparar_miniaturas ():
#FUNDO
    largura = 1080
    altura = 800

    caminho_origem = (f'assets/fundo.png')
    caminho_destino = (f'assets/resized_fundo.png')

    img = PilImage.open(caminho_origem)
    img_resize = img.resize((largura, altura), PilImage.Resampling.LANCZOS)
    img_resize.save(caminho_destino)
    print(f"Fundo gerado")
#MINIATURAS
    largura = 35
    altura = 30

    for i in range (1,10):
        caminho_origem = (f'assets/{i}.png')
        caminho_destino = (f'assets/mini_resized_{i}.png')

        try:
            if os.path.exists(caminho_origem):
                img = PilImage.open(caminho_origem)
                img_resize = img.resize((largura, altura), PilImage.Resampling.LANCZOS)
                img_resize.save(caminho_destino)
                print(f"miniatura {i} gerada")
            else:
                print (f"miniatura falhou, imagem {i} não encontrada")

        except Exception as e:
            print(f"Erro na imagem {i}: {e}")

preparar_miniaturas()

def colorir_imagens():
    VERDE = (0, 255, 0, 255)
    LARANJA = (255,165,0,265)

    cores = {"verde": VERDE, "laranja": LARANJA}

    for i in range(1,10):
        caminho_origem = (f'assets/mini_resized_{i}.png')

        try:
            img = PilImage.open(caminho_origem).convert("RGBA")
            dados = img.getdata()

            for nome_cor, valor_rgb, in cores.items():
                novos_dados = []
                for item in dados:
                    if item[0] < 150 and item[1] < 150 and item[2] < 150:
                            novos_dados.append(valor_rgb)
                    else:
                        novos_dados.append(item)
                
                img_colorida = PilImage.new(img.mode, img.size)
                img_colorida.putdata(novos_dados)

                caminho_destino = f"assets/mini_{nome_cor}_{i}.png"
                img_colorida.save(caminho_destino)
                print(f"Salvo em: {caminho_destino}")

        except Exception as e:
            print (f"Erro ao processar {i}: {e}")

colorir_imagens()