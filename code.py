import pygame
import random

# Inicialização do Pygame
pygame.init()

# Configurações da janela
LARGURA = 900
ALTURA = 650

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Você sabe como ajudar a natureza?")

# Fontes
fonte = pygame.font.SysFont("arial", 25)
fonte_titulo = pygame.font.SysFont("arial", 36, bold=True)
fonte_pequena = pygame.font.SysFont("arial", 19)

# Cores
BRANCO = (255, 255, 255)
VERDE = (45, 140, 75)
VERDE_ESCURO = (30, 100, 55)
VERDE_CLARO = (220, 245, 220)
FUNDO = (235, 250, 235)
PRETO = (40, 40, 40)
VERMELHO = (220, 70, 70)
CINZA = (210, 210, 210)

# Controle do jogo
estado = "inicio"

numero_atual = 0
pontuacao = 0
resposta_selecionada = None

perguntas_rodada = []


# Banco de perguntas
perguntas = [
    {
        "pergunta": "Onde devemos jogar garrafas plásticas?",
        "alternativas": [
            "No chão",
            "Na lixeira de recicláveis",
            "Nos rios",
            "No lixo orgânico"
        ],
        "correta": 1,
        "explicação": "Garrafas plásticas podem ser recicladas e transformadas em novos produtos."
    },
    {
        "pergunta": "Qual atitude ajuda a reduzir a produção de lixo?",
        "alternativas": [
            "Usar descartáveis",
            "Jogar tudo fora",
            "Reutilizar materiais",
            "Comprar mais embalagens"
        ],
        "correta": 2,
        "explicação": "Reutilizar materiais diminui a quantidade de lixo produzido."
    },
    {
        "pergunta": "Qual gás contribui para o efeito estufa?",
        "alternativas": [
            "Oxigênio",
            "Dióxido de carbono (CO2)",
            "Hélio",
            "Hidrogênio"
        ],
        "correta": 1,
        "explicação": "O CO2 e um dos gases que intensificam o efeito estufa."
    },
    {
        "pergunta": "Por que devemos economizar água?",
        "alternativas": [
            "Porque e essencial para a vida",
            "Porque nao tem utilidade",
            "Para produzir mais lixo",
            "Porque nao precisamos dela"
        ],
        "correta": 0,
        "explicação": "A agua e essencial para os seres vivos e deve ser utilizada conscientemente."
    },
    {
        "pergunta": "O que acontece quando queimamos lixo?",
        "alternativas": [
            "O ar fica mais limpo",
            "Nao acontece nada",
            "São liberados gases poluentes",
            "A natureza fica protegida"
        ],
        "correta": 2,
        "explicação": "A queima de lixo libera poluentes que prejudicam a saúde e o meio ambiente."
    },
    {
        "pergunta": "Qual destas atitudes ajuda a natureza?",
        "alternativas": [
            "Desmatar florestas",
            "Plantar arvores",
            "Poluir os rios",
            "Desperdicar agua"
        ],
        "correta": 1,
        "explicação": "As arvores absorvem CO2, protegem os solos e ajudam a biodiversidade."
    },
    {
        "pergunta": "O que significa 'reciclar'?",
        "alternativas": [
            "Transformar materiais usados em novos produtos",
            "Queimar materiais",
            "Jogar lixo nos rios",
            "Desperdicar recursos"
        ],
        "correta": 0,
        "explicação": "A reciclagem permite reaproveitar materiais e economizar recursos naturais."
    },
    {
        "pergunta": "Qual e uma consequência das mudancas climaticas?",
        "alternativas": [
            "Fim da poluição",
            "Aumento de eventos climáticos extremos",
            "Desaparecimento do efeito estufa",
            "Fim das secas"
        ],
        "correta": 1,
        "explicação": "As mudancas climáticas aumentam os riscos de ondas de calor, secas e chuvas intensas."
    },
    {
        "pergunta": "Como podemos evitar o desperdicio de alimentos?",
        "alternativas": [
            "Comprar mais do que precisamos",
            "Jogar todas as sobras fora",
            "Planejar as compras e aproveitar os alimentos",
            "Deixar os alimentos estragarem"
        ],
        "correta": 2,
        "explicação": "Planejar as compras evita desperdicios e reduz a producao de residuos."
    },
    {
        "pergunta": "Qual e a melhor atitude para proteger o meio ambiente?",
        "alternativas": [
            "Cada pessoa fazer sua parte",
            "Deixar a responsabilidade para os outros",
            "Produzir mais lixo",
            "Desperdiçar recursos naturais"
        ],
        "correta": 0,
        "explicação": "Pequenas atitudes individuais podem contribuir para um planeta mais sustentavel."
    }
]


# Desenhar textos na tela
def escrever(texto, fonte, cor, x, y):
    imagem = fonte.render(texto, True, cor)
    tela.blit(imagem, (x, y))


# Desenhar um botao
def desenhar_botao(texto, retangulo, cor, cor_texto=BRANCO):

    pygame.draw.rect(tela, cor, retangulo, border_radius=12)

    imagem = fonte.render(texto, True, cor_texto)

    posicao = imagem.get_rect(center=retangulo.center)

    tela.blit(imagem, posicao)


# Iniciar o quiz
def comecar_quiz():

    global estado, numero_atual, pontuacao
    global perguntas_rodada, resposta_selecionada

    numero_atual = 0
    pontuacao = 0
    resposta_selecionada = None

    perguntas_rodada = perguntas.copy()

    random.shuffle(perguntas_rodada)

    estado = "jogo"


# Verificar a resposta
def verificar_resposta(indice):

    global pontuacao, resposta_selecionada

    if resposta_selecionada is not None:
        return

    resposta_selecionada = indice

    pergunta_atual = perguntas_rodada[numero_atual]

    if indice == pergunta_atual["correta"]:

        pontuacao += 1


# Ir para a proxima pergunta
def proxima_pergunta():

    global numero_atual, estado, resposta_selecionada

    numero_atual += 1

    resposta_selecionada = None

    if numero_atual < len(perguntas_rodada):

        estado = "jogo"

    else:

        estado = "resultado"


# Desenhar a tela inicial
def tela_inicial():

    tela.fill(FUNDO)

    escrever("VOCÊ SABE COMO AJUDAR A NATUREZA?",
             fonte_titulo, VERDE_ESCURO, 75, 150)

    escrever("Descubra como pequenas atitudes podem",
             fonte, PRETO, 210, 260)

    escrever("fazer uma grande diferença para o planeta!",
             fonte, PRETO, 185, 300)

    escrever("Responda 10 perguntas e teste seus conhecimentos!",
             fonte_pequena, VERDE_ESCURO, 225, 365)

    botao = pygame.Rect(300, 450, 300, 65)

    desenhar_botao("COMEÇAR QUIZ", botao, VERDE)

    return botao


# Desenhar a tela do jogo
def tela_jogo():

    tela.fill(FUNDO)

    pergunta_atual = perguntas_rodada[numero_atual]

    escrever("VOCÊ SABE COMO AJUDAR A NATUREZA?",
             fonte_titulo, VERDE_ESCURO, 60, 35)

    escrever(
        "Pergunta " + str(numero_atual + 1) +
        " de " + str(len(perguntas_rodada)),
        fonte_pequena, PRETO, 370, 105
    )

    # Barra de progresso
    largura_barra = 600

    pygame.draw.rect(
        tela, CINZA,
        (150, 140, largura_barra, 15),
        border_radius=8
    )

    progresso = (numero_atual / len(perguntas_rodada)) * largura_barra

    pygame.draw.rect(
        tela, VERDE,
        (150, 140, progresso, 15),
        border_radius=8
    )

    escrever(pergunta_atual["pergunta"],
             fonte, PRETO, 90, 200)

    botoes = []

    # Criar os botoes das alternativas
    for i in range(4):

        botao = pygame.Rect(120, 270 + (i * 75), 660, 55)

        cor = BRANCO
        cor_texto = PRETO

        if resposta_selecionada is not None:

            if i == pergunta_atual["correta"]:

                cor = VERDE
                cor_texto = BRANCO

            elif i == resposta_selecionada:

                cor = VERMELHO
                cor_texto = BRANCO

        desenhar_botao(
            pergunta_atual["alternativas"][i],
            botao,
            cor,
            cor_texto
        )

        botoes.append(botao)

    # Mostrar explicacao depois da resposta
    if resposta_selecionada is not None:

        if resposta_selecionada == pergunta_atual["correta"]:

            escrever("Resposta correta! Muito bem!",
                     fonte_pequena, VERDE_ESCURO, 120, 575)

        else:

            escrever("Resposta incorreta!",
                     fonte_pequena, VERMELHO, 120, 575)

        escrever(
            pergunta_atual["explicação"],
            fonte_pequena, PRETO, 120, 600
        )

        botao_proximo = pygame.Rect(650, 570, 150, 50)

        desenhar_botao("PRÓXIMA", botao_proximo, VERDE)

        return botoes, botao_proximo

    return botoes, None


# Desenhar o resultado final
def tela_resultado():

    tela.fill(FUNDO)

    escrever("QUIZ CONCLUÍDO!",
             fonte_titulo, VERDE_ESCURO, 290, 140)

    escrever(
        "Voce acertou " + str(pontuacao) +
        " de " + str(len(perguntas_rodada)) + " perguntas!",
        fonte, PRETO, 270, 250
    )

    if pontuacao == len(perguntas_rodada):

        mensagem = "Perfeito! Voce e um defensor da natureza!"

    elif pontuacao >= 7:

        mensagem = "Muito bem! Voce conhece bastante sobre o meio ambiente!"

    elif pontuacao >= 4:

        mensagem = "Bom trabalho! Continue aprendendo!"

    else:

        mensagem = "Continue estudando e aprendendo a cuidar do planeta!"

    escrever(mensagem, fonte_pequena, VERDE_ESCURO, 100, 330)

    botao = pygame.Rect(300, 430, 300, 65)

    desenhar_botao("REFAZER O QUIZ", botao, VERDE)

    return botao


# Loop principal do jogo
rodando = True

while rodando:

    tela.fill(FUNDO)

    # Desenhar a tela correspondente ao estado atual
    if estado == "inicio":

        botao_iniciar = tela_inicial()

    elif estado == "jogo":

        botoes, botao_proximo = tela_jogo()

    elif estado == "resultado":

        botao_reiniciar = tela_resultado()

    # Detectar eventos
    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:

            rodando = False

        # Detectar cliques do mouse
        if evento.type == pygame.MOUSEBUTTONDOWN:

            if evento.button == 1:

                posicao_mouse = evento.pos

                if estado == "inicio":

                    if botao_iniciar.collidepoint(posicao_mouse):

                        comecar_quiz()

                elif estado == "jogo":

                    if resposta_selecionada is None:

                        for i, botao in enumerate(botoes):

                            if botao.collidepoint(posicao_mouse):

                                verificar_resposta(i)

                                break

                    elif botao_proximo is not None:

                        if botao_proximo.collidepoint(posicao_mouse):

                            proxima_pergunta()

                elif estado == "resultado":

                    if botao_reiniciar.collidepoint(posicao_mouse):

                        comecar_quiz()

    pygame.display.flip()

    pygame.time.Clock().tick(60)


# Encerrar o Pygame
pygame.quit()
