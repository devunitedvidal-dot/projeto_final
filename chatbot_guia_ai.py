# Adaptado do notebook NLTK — Aula (Chatbot de Atendimento)
# Versão expandida com 30+ intenções sobre o ecossistema Guia AI
# pip install nltk

import nltk
from nltk.chat.util import Chat, reflections

nltk.download("punkt", quiet=True)
nltk.download("wordnet", quiet=True)

patterns = [
    (r"oi|olá|ola|e aí|eai|hey|bom dia|boa tarde|boa noite",
     ["Olá! Sou o assistente do Guia AI. Posso ajudar com golpes, Open Finance, alertas, boletos, LGPD e muito mais.",
      "Oi! Bem-vindo ao Guia AI. Como posso ajudar você e sua família hoje?"]),
    (r"ajuda|help|menu|o que (você|voce) (sabe|faz)|comandos|tópicos|topicos",
     ["Posso responder sobre: Golpes (Pix, WhatsApp, consignado), Open Finance, Alertas da IA, Boletos/DDA, Cadastro, LGPD, XML e Sede. É só perguntar!"]),
    (r"(.*)o que é(.*)guia ai|o que (.*) aplicativo faz|sobre o (app|aplicativo)",
     ["O Guia AI é uma plataforma de segurança financeira familiar. Monitoramos contas de idosos via Open Finance (somente leitura) para detectar transações atípicas e prevenir golpes."]),
    (r"para quem|público|publico alvo|geração sanduíche|geracao sanduiche",
     ["Atendemos o filho/cuidador (Geração Sanduíche) que contrata e recebe alertas, e o idoso (60+) com interface simples e autonomia preservada."]),
    (r"como funciona|explica|me conte",
     ["Fluxo: 1) Idoso autoriza Open Finance. 2) IA analisa transações. 3) Anomalia gera alerta ao filho. 4) Família confirma legitimidade. 5) IA aprende com o feedback."]),
    (r"como (cadastr|registr|começ|comec)|primeiro passo|como (usar|instal)",
     ["Crie a conta do familiar, convide o idoso para autorizar o Open Finance e configure contatos de confiança. No MVP, registre movimentações no painel e exporte em XML."]),
    (r"\bgolpes?\b|\bfraudes?\b|estelionato|tipos de golpe|sobre golpe",
     ["Os golpes mais comuns que monitoramos: Golpe do Pix, falso funcionário do banco, consignado indevido, boleto falso e cartão clonado. Sobre qual quer saber mais?"]),
    (r"golpe (do )?pix|pix golpe|transferência suspeita|transferencia suspeita",
     ["O Golpe do Pix é uma das maiores ameaças. Detectamos Pix fora do horário, valores atípicos e destinatários desconhecidos, alertando o filho em tempo real."]),
    (r"whatsapp|telefone|ligação|ligacao|falso funcionário|falso funcionario|engenharia social",
     ["Golpes por WhatsApp e telefone são comuns. Orientamos nunca compartilhar senhas. Monitoramos movimentações atípicas após contatos suspeitos."]),
    (r"consignado|empréstimo|emprestimo|cartão clonado|cartao clonado",
     ["Empréstimos consignados indevidos e clonagem de cartão são frequentes. A IA identifica contratações fora do padrão e dispara alerta crítico."]),
    (r"caiu em golpe|fui enganad|perdi dinheiro|prejuízo|prejuizo|o que fazer",
     ["Ação imediata: 1) Ligue ao banco e bloqueie cartões. 2) Registre B.O. 3) Notifique o Guia AI. 4) Acompanhe pelo painel familiar."]),
    (r"boleto falso|fraude (de )?boleto",
     ["Boletos falsos têm código adulterado. O DDA lista apenas boletos legítimos no CPF do idoso, ajudando a identificar fraudes."]),
    (r"open finance|openfinance|api (do )?banco|conectar (a )?conta",
     ["Usamos Open Finance do BACEN para ler até 3 contas em modo Read-Only. O idoso autoriza e pode revogar a qualquer momento."]),
    (r"(.*)seguro(.*)|confiável|confiavel|posso confiar",
     ["Sim! Modo leitura estrita. Sem senhas, sem movimentação. Normas do Banco Central e LGPD."]),
    (r"privacidade|lgpd|dados pessoais|consentimento|revogar|autorização|autorizacao",
     ["O idoso controla o consentimento na Central LGPD: autoriza, consulta acessos e revoga permissões quando quiser."]),
    (r"roubar|movimentar|transferir|pagar|sacar|mexer (no|com) (dinheiro|saldo)",
     ["O Guia AI NÃO movimenta dinheiro. Somente monitoramos via Open Finance para proteger."]),
    (r"banco central|bacen|regulament",
     ["Integração segue o framework de Open Finance do Banco Central do Brasil."]),
    (r"inteligência artificial|inteligencia artificial|(.*)\bia\b(.*)|machine learning|algoritmo",
     ["Engine de IA com árvores de decisão para o Brasil: Pix fora de horário, transferências suspeitas e variação de gastos. Aprende com cada feedback."]),
    (r"(.*)alerta(.*)|notifica|como avisa|push",
     ["Anomalia gera alerta crítico e notificação push ao filho. Ele confirma com o idoso se é legítimo ou fraude."]),
    (r"falso positivo|erro (da )?ia|alerta errado|não foi fraude|nao foi fraude",
     ["Marque como falso positivo se legítimo. Meta: menos de 10%. A IA refina análises futuras com esse feedback."]),
    (r"madrugada|horário|horario|noite|fora do padrão|fora do padrao|atípic|atipic",
     ["Transações na madrugada ou horários incomuns elevam o score de risco (0 a 100) da nossa IA."]),
    (r"quantas contas|limite de conta|várias contas|varias contas",
     ["Consolidamos até 3 contas bancárias simultâneas por idoso em um único painel."]),
    (r"(.*)boleto(.*)|(.*)dda(.*)|contas do mês|contas do mes|vencimento",
     ["O DDA centraliza boletos do CPF do idoso, avisa vencimentos e previne pagamento de boletos falsos."]),
    (r"idoso|terceira idade|meu pai|minha mãe|minha mae|meus pais|sênior|senior",
     ["Interface do idoso: letras grandes, fluxo linear, alto contraste e voz. Proteção sem invasão."]),
    (r"filho|filha|cuidador|familiar|painel (do )?filho",
     ["Painel do filho: alertas em tempo real, relatórios consolidados e gestão de contatos de confiança."]),
    (r"acessibilidade|letra grande|voz|comando de voz|wcag|baixa visão|baixa visao",
     ["Seguimos W3C/WCAG: tipografia ampliada, alto contraste e assistente de voz para alertas."]),
    (r"preço|preco|quanto custa|plano|assinatura|mensalidade|custo",
     ["Assinatura mensal contratada pelo filho. Idoso usa gratuitamente. Consulte o site para valores."]),
    (r"carefull|concorr|diferencial|por que (escolher|usar)|vantagem",
     ["Diferenciais: foco Brasil (Pix, consignado), Open Finance BACEN, dupla interface e IA tropicalizada inspirada na Carefull (EUA)."]),
    (r"xml|exportar|importar|backup|armazenamento",
     ["Dados em XML. Exporte e importe .xml pelo painel. Arquivo padrão: data/dados_guia_ai.xml."]),
    (r"csv|excel|planilha|relatório|relatorio",
     ["Exporte relatórios CSV compatíveis com Excel pelo painel principal."]),
    (r"sede|endereço|endereco|mapa|onde fica|porto maravilha|rio de janeiro",
     ["Sede no Porto Maravilha, Rio de Janeiro — RJ. Veja o mapa na aba Sede."]),
    (r"contato|falar com (humano|pessoa|atendente)|suporte|email|e-mail|telefone",
     ["Suporte humano: suporte@guiaai.com.br ou @useguia.ai nas redes sociais."]),
    (r"não entendi|nao entendi|repete|pode repetir|explica de novo",
     ["Digite 'ajuda' para ver todos os temas: golpes, Open Finance, alertas, boletos, LGPD e mais."]),
    (r"obrigado|vlw|valeu|tchau|sair|até logo|ate logo|falou|flw",
     ["O Guia AI agradece seu contato. Proteja quem você ama!",
      "Até logo! Conte conosco para a segurança financeira da sua família."]),
]

chatbot = Chat(patterns, reflections)

FALLBACK = [
    "Não tenho certeza. Digite 'ajuda' para ver os temas disponíveis.",
    "Tente: 'Como funciona?', 'É seguro?', 'Golpe do Pix' ou 'Quanto custa?'.",
]

print("=" * 60)
print("Guia AI - Assistente Virtual (30+ temas treinados)")
print("Digite 'ajuda' para ver tópicos ou 'sair' para encerrar.")
print("=" * 60)

while True:
    user_input = input("Você: ")
    if user_input.lower().strip() in ["sair", "tchau", "encerrar", "quit", "exit"]:
        print("Guia AI: Sessão finalizada. Cuide bem das suas finanças familiares!")
        break
    response = chatbot.respond(user_input)
    if response is None:
        import random
        response = random.choice(FALLBACK)
    print("Guia AI:", response)
