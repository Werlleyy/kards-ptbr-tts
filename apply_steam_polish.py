import json

mod_path = r'c:\Users\Werlley\Documents\my games\Tabletop Simulator\Mods\Workshop\3326086280.json'
with open(mod_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

data['SaveName'] = 'KARDS - The WWII Card Game (PT-BR)'
data['GameMode'] = 'KARDS - The WWII Card Game (PT-BR)'

notebook_tabs = {
    '0': {
        'title': 'Guia Rápido (TTS)',
        'body': (
            '=== ATALHOS ÚTEIS NO TABLETOP SIMULATOR ===\n\n'
            '• ALT (segurar sobre a carta): Dá zoom para ler com facilidade\n'
            '• F: Virar carta ou marcador (ex.: Guarda / Protegido, Blindagem Pesada)\n'
            '• R: Embaralhar um deck\n'
            '• Q / E: Girar carta ou objeto\n'
            '• Números 1 a 9 (com o mouse sobre o deck): Compra 1 a 9 cartas direto para a mão\n'
            '• Botão Direito -> Pesquisar (Search): Procura qualquer carta dentro de um deck ou pilha\n'
            '• Clique Esquerdo / Direito nos Créditos: Aumenta ou diminui o contador de Créditos\n\n'
            '=== COMO COMEÇAR A PARTIDA ===\n'
            '1. Escolha um dos decks prontos na mesa (ou monte o seu de 40 cartas nas 9 nações à direita).\n'
            '2. Coloque o QG da sua nação principal na Linha de Apoio com 20 de vida.\n'
            '3. Embaralhe (R), compre 4 cartas e clique em INICIAR no cronômetro de turno!'
        ),
        'color': 'Grey',
        'visibleColor': {'r': 0.5, 'g': 0.5, 'b': 0.5},
        'id': 0
    },
    '1': {
        'title': 'Créditos (PT-BR)',
        'body': (
            '=== KARDS - THE WWII CARD GAME (PT-BR) ===\n\n'
            '• Tradução, organização de decks prontos, PDF de regras e acessórios em PT-BR.\n'
            '• Baseado no mod original da Oficina Steam (Workshop ID: 3326086280) criado por Thicky_Vicky.\n'
            '• Todos os direitos das artes e do jogo KARDS pertencem à 1939 Games.\n\n'
            'Bom jogo e boas batalhas!'
        ),
        'color': 'White',
        'visibleColor': {'r': 1.0, 'g': 1.0, 'b': 1.0},
        'id': 1
    }
}

data['TabStates'] = notebook_tabs

with open(mod_path, 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print('Updated SaveName, GameMode, and PT-BR Notebook tabs!')
