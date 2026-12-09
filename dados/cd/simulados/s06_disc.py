# Simulado 6 — Prova discursiva (P3): 2 questões (15 pontos, até 20 linhas) e 1 peça técnica (30 pontos, até 50 linhas).
# Cada aspecto: (código, descrição, valor máximo, o que se espera).
# Peça deste simulado: revisão de transcrição automática com erros (S1: pronunciamento; S2: ata sucinta; S3: debate com aparte; S4: sumário de sessão; S5: ata circunstanciada).

DISC = {
    "questoes": [
        {
            "n": 1,
            "titulo": "Questão 1",
            "linhas": 20,
            "valor": 15,
            "motivador": [
                "Das provas fornecidas pelo discurso, distinguem-se três espécies: umas residem no caráter moral do orador; outras, no modo como se dispõe o ouvinte; e outras, no próprio discurso, pelo que este demonstra ou parece demonstrar.",
                "Aristóteles. Retórica. Livro I, cap. 2 (com adaptações).",
            ],
            "comando": "Considerando que o fragmento de texto acima tem caráter unicamente motivador, redija um texto dissertativo acerca das provas retóricas no discurso parlamentar. Ao elaborar seu texto, aborde os seguintes aspectos:",
            "topicos": [
                "os conceitos de ethos, pathos e logos;",
                "um exemplo de recurso de discurso parlamentar associado a cada uma dessas provas;",
                "a importância de preservar esses recursos na edição do discurso para o registro oficial.",
            ],
            "aspectos": [
                ("2.1", "Apresentação e estrutura textuais: legibilidade, respeito às margens e indicação de parágrafos", 1.5,
                 "Texto dissertativo em parágrafos, com introdução breve, desenvolvimento dos três tópicos e fechamento."),
                ("2.2.1", "Conceitos", 4.5,
                 "Ethos: imagem de credibilidade que o orador constrói de si (caráter, competência, confiabilidade). Pathos: disposição emocional que o orador busca despertar no auditório. Logos: argumentação pelo próprio discurso — dados, exemplos, raciocínios dedutivos e indutivos. Três conceitos corretos: nota máxima; dois: parcial."),
                ("2.2.2", "Exemplos no discurso parlamentar", 4.5,
                 "Ethos: menção à trajetória profissional ou à atuação na base (\"falo como médico que fui...\"), tom respeitoso com os pares, citação de autoridade. Pathos: narrativas de casos concretos, imagens de sofrimento, ironia e indignação, perguntas retóricas, gradação. Logos: números oficiais, comparação entre dados, citação de dispositivos legais, encadeamento causa-consequência, refutação de objeções. Um exemplo pertinente para cada prova."),
                ("2.2.3", "Preservação na edição", 4.5,
                 "Explicar que essas provas são parte do conteúdo e da estratégia do orador; que o redator elimina marcas da produção oral (hesitações, truncamentos), mas preserva repetições enfáticas, ironias, citações, perguntas retóricas e dados, porque \"adicionam ao sentido ou ilustram o argumento\"; que suprimi-los alteraria a força do discurso e a imagem do orador e comprometeria a fidelidade do registro. Pode distinguir repetição involuntária de repetição retórica."),
            ],
            "padrao": [
                "Aristóteles classificou as provas que o próprio discurso fornece em três espécies. O ethos corresponde à imagem que o orador constrói de si: sua credibilidade, sua competência e sua retidão. O pathos diz respeito às emoções que o orador procura despertar no auditório, dispondo-o a acolher a tese. O logos é a prova que reside no próprio discurso, nos dados, nos exemplos e nos raciocínios que demonstram, ou parecem demonstrar, o que se afirma.",
                "No Parlamento, as três provas aparecem com frequência. Um deputado que se apresenta como médico com vinte anos de plantão antes de discutir a política de saúde mobiliza o ethos. Quando descreve profissionais que perderam colegas na pandemia ou recorre à ironia para expor a insuficiência de uma proposta, apela ao pathos. E, ao citar números oficiais de inflação ou comparar orçamentos, constrói a prova pelo logos.",
                "Esses recursos não podem ser tratados como excesso de oralidade. O redator elimina hesitações e truncamentos, próprios da produção em tempo real, mas preserva a repetição enfática, a pergunta retórica, a ironia e os dados citados, porque eles integram o argumento. Apagá-los mudaria a força do discurso e a imagem que o orador quis transmitir, e o registro deixaria de ser fiel ao que foi dito.",
            ],
        },
        {
            "n": 2,
            "titulo": "Questão 2",
            "linhas": 20,
            "valor": 15,
            "motivador": [
                "Um sistema pode errar dez artigos e preposições sem que o leitor perceba, e errar uma única vez o nome de um deputado ou o resultado de uma votação, com consequências sérias.",
                "Texto inédito, escrito para este simulado.",
            ],
            "comando": "Considerando que o fragmento de texto acima tem caráter unicamente motivador, redija um texto dissertativo acerca do controle de qualidade na produção do registro de debates com apoio de reconhecimento automático de fala. Ao elaborar seu texto, aborde os seguintes aspectos:",
            "topicos": [
                "o alcance e os limites da taxa de erro de palavras (WER) como medida de qualidade;",
                "dois critérios ou instrumentos de controle de qualidade aplicáveis ao registro;",
                "o papel da revisão humana e da padronização no resultado final.",
            ],
            "aspectos": [
                ("2.1", "Apresentação e estrutura textuais: legibilidade, respeito às margens e indicação de parágrafos", 1.5,
                 "Texto dissertativo em parágrafos, com introdução, desenvolvimento dos três tópicos e conclusão breve."),
                ("2.2.1", "WER: alcance e limites", 4.5,
                 "Definir a WER como (substituições + inserções + eliminações) ÷ número de palavras da referência; útil para comparar sistemas e acompanhar a evolução; limites: trata todos os erros com o mesmo peso, não mede a atribuição de falas (diarização), a pontuação, a padronização nem o sentido; depende da transcrição de referência; pode passar de 100%."),
                ("2.2.2", "Critérios e instrumentos", 4.5,
                 "Citar DOIS entre: classificação dos erros por gravidade (críticos: nomes, números, resultados de votação, atribuição de fala, inversão de sentido; leves: forma); revisão por amostragem por segundo revisor; indicadores de prazo de publicação; registro da etapa em que o erro foi introduzido (captação, ASR, revisão, edição); listas de verificação; retroalimentação das correções para listas lexicais e ajuste do sistema; detecção automática de alucinações e de trechos de baixa confiança."),
                ("2.2.3", "Revisão humana e padronização", 4.5,
                 "Explicar que a revisão humana com conferência no áudio e em fontes (roteiros, painel de votação, vídeo) garante a fidelidade e a atribuição correta; que o manual de padronização assegura uniformidade (números, siglas, tratamentos, identificação de oradores, marcações como \"fora do microfone\"); que ambos sustentam a confiabilidade e a fé pública do registro."),
            ],
            "padrao": [
                "A taxa de erro de palavras, obtida pela soma de substituições, inserções e eliminações dividida pelo número de palavras da transcrição de referência, é a medida mais usada para avaliar sistemas de reconhecimento de fala. Ela permite comparar ferramentas e acompanhar sua evolução, mas trata todos os erros da mesma forma: trocar um artigo vale tanto quanto trocar o nome de um deputado. Também não mede a correta atribuição das falas, a pontuação nem a padronização do texto.",
                "Por isso, o controle de qualidade do registro precisa de outros instrumentos. O primeiro é a classificação dos erros por gravidade, que separa os críticos — nomes, números, resultados de votação, troca de orador — dos que afetam apenas a forma. O segundo é a revisão por amostragem, feita por um segundo revisor, que permite identificar padrões e a etapa em que os erros surgem, da captação do áudio à edição final.",
                "Nenhum indicador substitui, porém, a revisão humana. É o analista quem confere o texto com o áudio e com fontes como o painel de votação, identifica cada orador e decide o que fazer com trechos inaudíveis. A padronização, apoiada em manual, garante que números, siglas e tratamentos sejam grafados sempre da mesma forma. Juntas, revisão e padronização asseguram a confiabilidade que se espera de um registro oficial.",
            ],
        },
    ],
    "peca": {
        "titulo": "Peça técnica",
        "linhas": 50,
        "valor": 30,
        "motivador": [
            "Saída do sistema de reconhecimento automático de fala para trecho de sessão deliberativa realizada em 9 de dezembro de 2026 (nomes, partidos e dados fictícios). Informações do roteiro da sessão: Presidente, Deputado Marcos Vale; oradores inscritos, Deputada Joana Prates (PNB-AM) e Deputado Heitor Lima (PDC-SP); matéria em discussão: Projeto de Lei n.º 4.120, de 2026, que cria o Programa de Barcos Escolares na Amazônia. Painel: requerimento de encerramento da discussão aprovado por 301 votos SIM e 102 NÃO.",
            "[Locutor 1] com a palavra para discutir a deputada joana prates",
            "[Locutor 2] obrigada presidente eh o projeto quatro mil cento e vinte ele ele cria o programa de barcos escolares lá na amazônia né onde as crianças elas navegam até três horas pra chegar na escola três horas presidente os barcos que tem hoje são velhos não tem colete salva vidas não tem cobertura eu vou votar sim e peço o voto dos colegas",
            "[Locutor 3] deputada vossa excelência me concede um aparte",
            "[Locutor 2] concedo",
            "[Locutor 3] só pra dizer que no meu estado são paulo a gente não tem esse problema mas eu apoio o projeto porque ele é um projeto de justiça obrigado por assistir",
            "[Locutor 2] agradeço deputado heitor lima era isso presidente",
            "[Locutor 1] em votação o requerimento de encerramento da discussão votaram sim trezentos e um não cento e dois aprovado",
        ],
        "comando": "Na condição de analista legislativo responsável pelo registro e pela redação dos debates, revise a saída do sistema acima e elabore a versão editada do trecho, para publicação no Diário da Câmara dos Deputados, com base no roteiro e no painel. Ao elaborar sua peça, observe os seguintes aspectos:",
        "topicos": [
            "identificação correta de cada orador, em substituição aos rótulos do sistema, e preservação da sequência das intervenções, inclusive o pedido e a concessão do aparte;",
            "supressão de trecho gerado pelo sistema sem correspondência na fala e eliminação das marcas próprias da oralidade, com pontuação, maiúsculas e adequação à norma-padrão;",
            "padronização de números, proposição, nomes próprios, formas de tratamento e resultado da votação, conferidos com o roteiro e o painel;",
            "fidelidade ao conteúdo, sem acréscimos nem omissões de informações.",
        ],
        "aspectos": [
            ("2.1", "Apresentação e estrutura: legibilidade, margens e separação das intervenções", 2.0,
             "Cada intervenção em parágrafo próprio, iniciado pela identificação do orador, em caixa-alta, seguida de travessão."),
            ("2.2.1", "Identificação dos oradores e sequência", 8.0,
             "Locutor 1 = O SR. PRESIDENTE (Deputado Marcos Vale); Locutor 2 = A SRA. JOANA PRATES (PNB-AM. Sem revisão da oradora.); Locutor 3 = O SR. HEITOR LIMA (PDC-SP). Identificar o aparteante pela resposta da oradora (\"agradeço, Deputado Heitor Lima\") e pelo roteiro; manter pedido e concessão do aparte e a ordem: palavra, discurso, aparte, retomada, votação."),
            ("2.2.2", "Correções de reconhecimento e retextualização", 9.0,
             "Suprimir \"obrigado por assistir\" (alucinação, sem correspondência na fala); eliminar \"eh\", \"né\", repetições involuntárias (\"ele ele\") e pronome-cópia (\"as crianças elas navegam\"); manter a repetição enfática \"três horas, Presidente\" (opcional, com justificativa de ênfase); formas plenas (\"para\"); concordância (\"os barcos que há hoje\" ou \"que existem hoje são velhos, não têm colete salva-vidas nem cobertura\"); \"salva-vidas\" com hífen; pontuação e maiúsculas (nomes, Amazônia, São Paulo); \"V.Exa.\"; fecho \"Era o que tinha a dizer, Sr. Presidente\" ou equivalente."),
            ("2.2.3", "Padronização e conferência com o roteiro e o painel", 6.0,
             "\"Projeto de Lei n.º 4.120, de 2026\"; \"Programa de Barcos Escolares\"; \"3 horas\"; \"Estado de São Paulo\"; resultado conforme o painel: \"SIM: 301; NÃO: 102\" ou \"Votaram SIM 301 Srs. Deputados; e NÃO, 102\"; \"Aprovado o requerimento\"; nomes corretos dos oradores com partido e UF na primeira intervenção."),
            ("2.2.4", "Fidelidade", 5.0,
             "Manter todas as informações: crianças navegam até 3 horas; barcos velhos, sem colete salva-vidas e sem cobertura; voto favorável e pedido de apoio; ausência do problema em São Paulo e apoio do aparteante por se tratar de projeto de justiça. Sem acréscimos (por exemplo, dados sobre a Amazônia não ditos) nem juízos do redator."),
        ],
        "padrao": [
            "O SR. PRESIDENTE (Deputado Marcos Vale) — Concedo a palavra, para discutir, à Deputada Joana Prates.",
            "A SRA. JOANA PRATES (PNB-AM. Sem revisão da oradora.) — Obrigada, Sr. Presidente. O Projeto de Lei n.º 4.120, de 2026, cria o Programa de Barcos Escolares na Amazônia, onde as crianças navegam até 3 horas para chegar à escola — 3 horas, Sr. Presidente! Os barcos que existem hoje são velhos, não têm colete salva-vidas nem cobertura. Votarei \"sim\" e peço o voto dos colegas.",
            "O SR. HEITOR LIMA (PDC-SP) — Deputada, V.Exa. me concede um aparte?",
            "A SRA. JOANA PRATES — Concedo.",
            "O SR. HEITOR LIMA — Apenas para dizer que, no meu Estado, São Paulo, não temos esse problema, mas apoio o projeto, porque se trata de um projeto de justiça. Obrigado.",
            "A SRA. JOANA PRATES — Agradeço ao Deputado Heitor Lima. Era o que tinha a dizer, Sr. Presidente.",
            "O SR. PRESIDENTE (Deputado Marcos Vale) — Em votação o requerimento de encerramento da discussão. Votaram SIM 301 Srs. Deputados; e NÃO, 102. Aprovado o requerimento.",
        ],
    },
}
