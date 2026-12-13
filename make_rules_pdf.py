from PIL import Image, ImageDraw, ImageFont

PDF_PATH = r'C:\Users\Werlley\.gemini\antigravity\scratch\kards-ptbr-tts\kards_regras_ptbr.pdf'

pages = [
    ('1. VISAO GERAL E REGRAS BASICAS', [
        ('Objetivo do Jogo', 'Cada jogador controla um Quartel-General (QG) com 20 de vida. Vence quem reduzir a vida do QG inimigo para 0.'),
        ('Inicio da Partida', 'Cada jogador comeca com 4 cartas na mao (podendo trocar cartas na 1a rodada - Mulligan) e 1 Credito. Quem joga primeiro nao compra carta no 1o turno.'),
        ('Campo de Batalha', 'O tabuleiro tem 2 Linhas de Apoio (uma para cada jogador, max. 4 unidades + QG) e 1 Linha de Frente central (disputada, max. 5 unidades).'),
        ('Controle da Linha de Frente', 'Apenas um jogador pode controlar a Linha de Frente por vez. Se ela estiver vazia, qualquer unidade terrestre pode avancar para ocupa-la.'),
        ('Montagem de Baralho (Deck)', 'Todo baralho tem exatamente 40 cartas (39 cartas + 1 QG). Voce escolhe 1 Nacao Principal (min. 27 cartas) e 1 Nacao Aliada (max. 12 cartas).'),
        ('Limites por Raridade', 'Padrao (Standard): ate 4 copias | Limitada (Limited): ate 3 copias | Especial (Special): ate 2 copias | Elite: apenas 1 copia por baralho.'),
    ]),
    ('2. SISTEMA DE CREDITS (CREDITOS)', [
        ('Ganho por Turno', 'No inicio de cada turno, sua capacidade maxima de Creditos aumenta em +1 (ate o limite de 12) e todos os seus Creditos sao recarregados.'),
        ('Custo de Implantacao', 'Numero grande no canto superior esquerdo da carta. E o custo em Creditos para jogar a carta da sua mao para o campo ou ativar uma Ordem.'),
        ('Custo de Operacao', 'Numero menor abaixo do custo de implantacao. E o custo pago toda vez que a unidade ja em campo se move ou ataca.'),
        ('Creditos Nao Cumulativos', 'Creditos nao gastos no turno sao perdidos ao passar a vez (a menos que uma habilidade diga o contrario). Planeje suas jogadas para aproveitar o maximo.'),
        ('Excesso e Reducao de Custo', 'Alguns efeitos aumentam ou reduzem permanentemente ou temporariamente o custo das cartas na mao, ou geram Creditos extras apenas para aquele turno.'),
    ]),
    ('3. TIPOS DE CARTAS', [
        ('Infantaria', 'Unidades terrestres de custo baixo a medio. Precisam estar na Linha de Frente para atacar o QG inimigo (ou unidades na Linha de Apoio inimiga).'),
        ('Tanques', 'Unidades blindadas fortes. Muitos possuem Blitz (podem atacar ou avancar no turno em que entram). Precisam avancar para a Frente para atacar o QG.'),
        ('Artilharia', 'Unidades de longo alcance. Podem atacar qualquer unidade ou QG inimigo direto da Linha de Apoio e NAO sofrem dano de contra-ataque ao atacar.'),
        ('Cacas (Fighters)', 'Unidades aereas ageis. Atacam qualquer alvo no campo de batalha da Linha de Apoio e protegem sua linha contra Bombardeiros inimigos.'),
        ('Bombardeiros', 'Unidades aereas pesadas. Atacam qualquer alvo a distancia e nao sofrem contra-ataque de unidades terrestres ou QG (apenas de Cacas).'),
        ('Ordens e Contramedidas', 'Ordens (!) sao magias de efeito imediato. Contramedidas (?) ficam ocultas e ativam automaticamente quando o inimigo cumpre a condicao no turno dele.'),
    ]),
    ('4. PALAVRAS-CHAVE (KEYWORDS) - PARTE 1', [
        ('Guarda (Guard)', 'Unidades adjacentes na mesma linha nao podem ser atacadas enquanto a unidade com Guarda estiver viva ali.'),
        ('Emboscada (Ambush)', 'Quando atacada pela primeira vez no turno, causa seu dano primeiro ao atacante. Se destruir o atacante, nao sofre dano de combate.'),
        ('Blitz', 'A unidade pode se mover ou atacar imediatamente no mesmo turno em que foi implantada no campo de batalha.'),
        ('Furia (Fury)', 'A unidade pode atacar duas vezes por turno (pagando o custo de operacao em cada ataque).'),
        ('Cortina de Fumaca (Smokescreen)', 'Nao pode ser alvo de ataques nem de ordens inimigas ate atacar, se mover ou perder a habilidade.'),
        ('Blindagem Pesada (Heavy Armor X)', 'Reduz todo dano de combate (ataques de unidades) recebido por esta unidade em X pontos.'),
        ('Choque (Shock)', 'Quando esta unidade ataca outra unidade, o alvo nao causa dano de contra-ataque.'),
    ]),
    ('5. PALAVRAS-CHAVE (KEYWORDS) - PARTE 2', [
        ('Imobilizado (Pinned)', 'A unidade nao pode se mover nem atacar ate o final do proximo turno do seu dono.'),
        ('Suprimido (Suppressed)', 'Remove todas as habilidades de texto, palavras-chave e modificacoes de status da carta.'),
        ('Encoberto (Covert)', 'Entra em campo oculto para o inimigo. E revelado ao atacar, usar habilidade ou sofrer dano.'),
        ('Mobilizar (Mobilize)', 'Ganha +1/+1 no inicio do seu turno se nao tiver atacado nem se movido no turno anterior.'),
        ('Veterano (Veteran)', 'Unidade que evolui para uma versao mais forte ao cumprir sua condicao especifica.'),
        ('Pinca (Pincer) e Salvage', 'Pinca ativa efeito ao posicionar ou atacar em conjunto. Salvage reaproveita recursos ou cartas quando unidades sao destruidas.'),
        ('Inteligencia / Exilio / Desenvolver', 'Inteligencia revela cartas da mao/baralho inimigo. Exilio representa tropas estrangeiras. Desenvolver permite escolher 1 entre 3 cartas.'),
    ]),
    ('6. MODOS DE JOGO', [
        ('Batalha Padrao (Ranqueada / Casual)', 'Modo principal 1x1 com decks de 40 cartas. Na ranqueada voce sobe de patente ate o posto de Marechal de Campo.'),
        ('Modo Classico', 'Modo com conjunto limitado de cartas e regras tradicionais, ideal para quem prefere partidas mais simples sem mecanicas recentes.'),
        ('Draft (Arena)', 'Monte um baralho escolhendo cartas entre 3 opcoes por vez e jogue ate conseguir 7 vitorias ou sofrer 3 derrotas.'),
        ('Escaramuca (Skirmish)', 'Eventos especiais de fim de semana com regras unicas e criativas (ex.: custos reduzidos ou restricoes de nacao).'),
        ('Campanhas / Treino (PvE)', 'Missoes historicas e partidas contra a IA para testar novos decks e aprender as mecanicas de cada nacao.'),
    ]),
    ('7. DICAS ESTRATEGICAS', [
        ('1. Controle da Linha de Frente', 'Avance para a Linha de Frente quando tiver vantagem ou protecao (como Guarda). Avancar sem apoio pode fazer voce perder a unidade de graca.'),
        ('2. Trocas Favoraveis', 'Sempre tente usar Ordens, Artilharia ou Bombardeiros para destruir unidades inimigas sem perder as suas no contra-ataque.'),
        ('3. Gerencie sua Mao', 'Nao gaste todas as suas cartas nos primeiros turnos. Cartas que compram mais cartas garantem folego no meio e fim do jogo.'),
        ('4. Cuidado com Contramedidas', 'Se o inimigo deixou Creditos sobrando com cartas ocultas (?), teste com uma unidade fraca ou ordem barata antes de arriscar sua melhor carta.'),
        ('5. Proteja seu QG', 'Mesmo focando no QG inimigo, limpe ameacas perigosas com Furia ou ataque alto antes que elas acabem com seus 20 de vida.'),
    ])
]

imgs = []
for idx, (sec_title, items) in enumerate(pages, 1):
    im = Image.new('RGB', (1240, 1754), (242, 238, 228))
    draw = ImageDraw.Draw(im)
    draw.rectangle([(0, 0), (1240, 155)], fill=(34, 38, 42))
    try:
        f_head = ImageFont.truetype('arialbd.ttf', 38)
        f_sub = ImageFont.truetype('arialbd.ttf', 26)
        f_body = ImageFont.truetype('arial.ttf', 23)
    except Exception:
        f_head = ImageFont.load_default()
        f_sub = ImageFont.load_default()
        f_body = ImageFont.load_default()

    draw.text((100, 56), sec_title, fill=(235, 220, 185), font=f_head)
    y = 200
    for label, desc in items:
        draw.text((100, y), label, fill=(135, 38, 28), font=f_sub)
        y += 36
        words = desc.split(' ')
        line = ''
        for w in words:
            test = (line + ' ' + w).strip()
            if len(test) > 74:
                draw.text((100, y), line, fill=(38, 38, 38), font=f_body)
                y += 32
                line = w
            else:
                line = test
        if line:
            draw.text((100, y), line, fill=(38, 38, 38), font=f_body)
            y += 32
        y += 24

    draw.text((1000, 1685), f'Pagina {idx} / {len(pages)}', fill=(110, 110, 110), font=f_body)
    imgs.append(im)

imgs[0].save(PDF_PATH, 'PDF', resolution=150.0, save_all=True, append_images=imgs[1:])
print('Created 7-page detailed PT-BR PDF:', PDF_PATH)
