# Simulado 2 — Prova discursiva (P3): 2 questões (15 pontos, até 20 linhas) e 1 peça técnica (30 pontos, até 50 linhas).
# Cada aspecto: (código, descrição, valor máximo, o que se espera).
# Peça deste simulado: ata sucinta de reunião de comissão (o Simulado 1 cobrou pronunciamento editado + sumário).

DISC = {
    "questoes": [
        {
            "n": 1,
            "titulo": "Questão 1",
            "linhas": 20,
            "valor": 15,
            "motivador": [
                "Quem lê o registro de uma sessão parlamentar encontra deputados de todas as regiões do país, com trajetórias e repertórios muito distintos. Na tribuna, essas diferenças aparecem na pronúncia, no vocabulário e na construção das frases. No texto publicado, porém, todos falam a mesma língua escrita — e a forma como se chega a esse resultado diz muito sobre a concepção de língua de quem redige.",
            ],
            "comando": "Considerando que o fragmento de texto acima tem caráter unicamente motivador, redija um texto dissertativo acerca do tratamento da variação linguística na edição de discursos parlamentares para publicação. Ao elaborar seu texto, aborde os seguintes aspectos:",
            "topicos": [
                "conceito de variação linguística, com duas de suas dimensões, exemplificadas;",
                "relação entre norma-padrão e preconceito linguístico;",
                "limites da intervenção do redator na adequação do discurso à modalidade escrita.",
            ],
            "aspectos": [
                ("2.1", "Apresentação e estrutura textuais: legibilidade, respeito às margens e indicação de parágrafos", 1.5,
                 "Texto dissertativo em parágrafos, com introdução, desenvolvimento dos três tópicos e conclusão breve."),
                ("2.2.1", "Variação linguística: conceito e duas dimensões exemplificadas", 4.5,
                 "Definir variação como propriedade inerente às línguas, que variam conforme fatores geográficos, sociais, situacionais e de modalidade, sem que uma variedade seja intrinsecamente superior. Citar e exemplificar DUAS entre: diatópica (regional: \"mandioca/aipim/macaxeira\"); diastrática (grupo social, escolaridade, idade); diafásica (grau de formalidade: \"pra\" × \"para\"); diamésica (fala × escrita); diacrônica (no tempo). Nota máxima: conceito + duas dimensões exemplificadas. Uma dimensão, ou duas sem exemplo: metade."),
                ("2.2.2", "Norma-padrão e preconceito linguístico", 4.5,
                 "Explicar que a norma-padrão é um modelo idealizado e convencional, exigido em determinados contextos (documentos oficiais, registro publicado), e que o preconceito linguístico consiste em desqualificar falantes por sua variedade, confundindo diferença com erro. Reconhecer que adequar o texto à norma no registro escrito não significa julgar o orador nem considerar sua fala inferior: trata-se de adequação ao gênero e à modalidade."),
                ("2.2.3", "Limites da intervenção do redator", 4.5,
                 "Apontar que o redator elimina marcas próprias da oralidade (hesitações, repetições, truncamentos) e ajusta concordância, regência e pontuação, mas preserva o conteúdo, os argumentos, o estilo e as escolhas expressivas do orador (regionalismos intencionais, ironia, ênfase), sem acrescentar nem omitir informações. Mencionar a fidelidade como critério central e, se possível, a revisão pelo orador."),
            ],
            "padrao": [
                "A variação linguística é propriedade de toda língua viva: os falantes empregam formas diferentes conforme a região de origem, o grupo social, a situação de comunicação e a modalidade, falada ou escrita. A dimensão diatópica explica que um deputado do Nordeste diga \"macaxeira\" onde um gaúcho diria \"aipim\"; a diafásica explica que o mesmo parlamentar use \"pra\" num aparte espontâneo e \"para\" num discurso lido. Nenhuma dessas variedades é, em si, superior às outras.",
                "A norma-padrão é um modelo convencional, exigido em textos oficiais como o registro publicado das sessões. Adotá-la não equivale a considerar inadequada a fala do orador; preconceito linguístico é justamente confundir diferença com erro e desqualificar o falante pela variedade que usa. Ao editar o discurso, o redator adapta o texto ao gênero e à modalidade escrita, não corrige a pessoa.",
                "Essa adaptação tem limites claros. Cabe eliminar hesitações, repetições e truncamentos e ajustar concordância, regência e pontuação, mas não alterar o conteúdo, os argumentos ou o estilo do orador. Regionalismos usados de forma intencional, ênfases e ironias devem ser mantidos, e nenhuma informação pode ser acrescentada ou omitida. Assim, o registro respeita ao mesmo tempo a norma exigida pelo documento e a identidade de quem falou.",
            ],
        },
        {
            "n": 2,
            "titulo": "Questão 2",
            "linhas": 20,
            "valor": 15,
            "motivador": [
                "Grande parte dos projetos de lei aprovados pela Câmara dos Deputados jamais chega a ser votada no Plenário: sua tramitação na Casa se encerra nas comissões, que os discutem e votam de forma conclusiva.",
            ],
            "comando": "Considerando que o fragmento de texto acima tem caráter unicamente motivador, redija um texto dissertativo acerca da apreciação conclusiva de projetos de lei pelas comissões da Câmara dos Deputados. Ao elaborar seu texto, aborde os seguintes aspectos:",
            "topicos": [
                "conceito de apreciação conclusiva e seu fundamento constitucional;",
                "três hipóteses em que o Regimento Interno exclui a apreciação conclusiva;",
                "o recurso ao Plenário: legitimados, prazo e efeito.",
            ],
            "aspectos": [
                ("2.1", "Apresentação e estrutura textuais: legibilidade, respeito às margens e indicação de parágrafos", 1.5,
                 "Texto dissertativo em parágrafos, com introdução, desenvolvimento dos três tópicos e conclusão breve."),
                ("2.2.1", "Conceito e fundamento constitucional", 4.5,
                 "Explicar que, na apreciação conclusiva, a comissão discute e vota o projeto de lei com dispensa da competência do Plenário, de modo que sua decisão encerra a tramitação na Casa (aprovado, segue ao Senado ou à sanção; rejeitado, é arquivado). Fundamento: art. 58, § 2.º, I, da CF, regulamentado pelo art. 24, II, do RICD."),
                ("2.2.2", "Três exceções regimentais", 4.5,
                 "Citar TRÊS entre as hipóteses do art. 24, II, do RICD: projetos de lei complementar; de código; de iniciativa popular; de comissão; de matéria indelegável (art. 68, § 1.º, da CF); oriundos do Senado ou por ele emendados que tenham sido aprovados pelo Plenário de qualquer das Casas; com pareceres divergentes; em regime de urgência. 1,5 ponto por hipótese correta."),
                ("2.2.3", "Recurso ao Plenário", 4.5,
                 "Informar que um décimo dos membros da Casa pode interpor recurso para que o projeto seja apreciado pelo Plenário, no prazo de cinco sessões contado da publicação do anúncio no Diário da Câmara e no avulso da Ordem do Dia (art. 132, § 2.º, do RICD; CF, art. 58, § 2.º, I). Efeito: se o recurso for provido pelo Plenário, a competência do Plenário não é dispensada e o projeto, no todo ou em parte, passa a ser discutido e votado por ele; a parte não recorrida não pode ser emendada (art. 120, § 5.º)."),
            ],
            "padrao": [
                "A apreciação conclusiva é a prerrogativa de as comissões discutirem e votarem projetos de lei com dispensa da competência do Plenário. Aprovado ou rejeitado pela comissão, o projeto tem sua tramitação na Câmara encerrada, sem passar pelo Plenário. O instituto tem fundamento no art. 58, § 2.º, I, da Constituição Federal e é disciplinado pelo art. 24, II, do Regimento Interno da Câmara dos Deputados.",
                "O Regimento, porém, exclui da apreciação conclusiva diversas espécies de projetos, entre elas os de lei complementar, os de código e os de iniciativa popular. Também ficam fora dela os projetos que recebam pareceres divergentes das comissões e os que tramitem em regime de urgência, os quais devem ser decididos pelo Plenário.",
                "Mesmo quando a comissão aprova ou rejeita conclusivamente o projeto, a decisão pode ser revista. Um décimo dos membros da Casa pode recorrer ao Plenário no prazo de cinco sessões, contado da publicação do anúncio no Diário da Câmara dos Deputados. Provido o recurso, o Plenário passa a discutir e votar a matéria, no todo ou na parte impugnada. Desse modo, o sistema concilia a celeridade do trabalho das comissões com o controle pela maioria da Casa.",
            ],
        },
    ],
    "peca": {
        "titulo": "Peça técnica",
        "linhas": 50,
        "valor": 30,
        "motivador": [
            "Transcrição literal de reunião de comissão permanente da Câmara dos Deputados, realizada em 10 de novembro de 2026 (terça-feira), no Plenário 10 do Anexo II (nomes e dados fictícios):",
            "O SR. PRESIDENTE (Deputado Paulo Rezende) — Boa tarde a todos. Havendo número regimental, declaro aberta a 32ª Reunião Deliberativa Extraordinária da Comissão de Educação. São 14 horas e 12 minutos. Encontram-se à disposição dos senhores cópias da ata da reunião anterior. Pergunto se há pedido de leitura... Não havendo, coloco em votação. Os que aprovam permaneçam como se acham. (Pausa.) Aprovada.",
            "Item 1 da pauta. Projeto de Lei nº 1.234, de 2026, do Deputado Ivo Matos, que institui a semana nacional de leitura nas escolas públicas. A Relatora é a Deputada Lúcia Prado, que já tá aqui, né. Com a palavra a Relatora.",
            "A SRA. LÚCIA PRADO — Obrigada, Presidente. Olha, o projeto é muito meritório. O nosso voto é pela aprovação, com uma emenda que eu tô apresentando pra deixar claro que a semana vai ser a semana do dia 18 de abril, que é o Dia Nacional do Livro Infantil. É isso, Presidente.",
            "O SR. PRESIDENTE (Deputado Paulo Rezende) — Em discussão o parecer. (Pausa.) O Deputado Carlos Nunes pediu a palavra.",
            "O SR. CARLOS NUNES — Só pra registrar, Presidente, que eu voto a favor, mas acho que a gente devia incluir também as escolas privadas. Fica aí a sugestão pro autor.",
            "O SR. PRESIDENTE (Deputado Paulo Rezende) — Registrado. Não havendo mais quem queira discutir, encerro a discussão. Em votação o parecer da Relatora. Os que aprovam permaneçam como se acham. (Pausa.) Aprovado o parecer, contra o voto do Deputado Rui Teles.",
            "Item 2. Requerimento nº 45, de 2026, da Deputada Ana Leme, que requer a realização de audiência pública para debater a evasão escolar no ensino médio. Em votação. (Pausa.) Aprovado.",
            "Nada mais havendo a tratar, vou encerrar a reunião, antes convocando reunião deliberativa ordinária pra amanhã, quarta-feira, dia 11, às 10 horas. Está encerrada a reunião. São 14 horas e 40 minutos.",
        ],
        "comando": "Na condição de analista legislativo responsável pelo registro das reuniões da comissão, elabore, com base na transcrição literal acima, a ata sucinta da reunião, destinada à publicação. Ao elaborar sua peça, observe os seguintes aspectos:",
        "topicos": [
            "cabeçalho e abertura com a identificação da comissão, do tipo e do número da reunião, da data, do horário, do local e de quem presidiu;",
            "registro fiel e objetivo de todas as deliberações, na ordem em que ocorreram, com identificação das proposições, de seus autores e relatores, dos pareceres e dos resultados, incluídos os votos contrários e as manifestações registradas;",
            "linguagem impessoal, em terceira pessoa e no pretérito, sem marcas de oralidade nem transcrição de falas;",
            "encerramento com o horário, a convocação da reunião seguinte e o fecho próprio de ata.",
        ],
        "aspectos": [
            ("2.1", "Apresentação e estrutura: legibilidade, margens e organização em blocos (abertura, ata anterior, Ordem do Dia, encerramento)", 2.0,
             "Ata organizada em blocos ou parágrafos que acompanhem a sequência da reunião, com título que identifique a comissão e a reunião."),
            ("2.2.1", "Fidelidade e completude das deliberações", 9.0,
             "Registrar TODAS as informações relevantes: aprovação da ata anterior sem leitura; PL n.º 1.234/2026 (autor Dep. Ivo Matos; ementa; Relatora Dep. Lúcia Prado; parecer pela aprovação com emenda que fixa a semana do dia 18 de abril, Dia Nacional do Livro Infantil); discussão pelo Dep. Carlos Nunes, com a sugestão de incluir escolas privadas; aprovação do parecer contra o voto do Dep. Rui Teles; Requerimento n.º 45/2026 (Dep. Ana Leme; audiência pública sobre evasão escolar no ensino médio) aprovado. Desconto proporcional a cada omissão, acréscimo ou distorção (por exemplo, registrar que a sugestão foi incorporada ou que houve votação nominal)."),
            ("2.2.2", "Linguagem própria de ata", 8.0,
             "Terceira pessoa, pretérito perfeito, frases objetivas e impessoais (\"O Presidente declarou abertos os trabalhos\"; \"Foi aprovado o parecer\"). Eliminação de marcas de oralidade (né, tá, tô, pra, olha) e de falas em discurso direto. Correção gramatical e pontuação adequada. Desconto por marca de oralidade mantida, mudança de pessoa ou tempo verbal inadequado."),
            ("2.2.3", "Padronização e dados formais", 5.0,
             "Identificação completa no cabeçalho (Comissão de Educação; 32.ª Reunião Deliberativa Extraordinária; 10 de novembro de 2026; Plenário 10 do Anexo II; Presidente Dep. Paulo Rezende); horários de abertura (14h12) e encerramento (14h40); proposições na forma padronizada (Projeto de Lei n.º 1.234, de 2026; Requerimento n.º 45, de 2026); ementa entre aspas; nomes dos parlamentares precedidos de \"Deputado(a)\" ou \"Sr./Sra.\" de modo uniforme."),
            ("2.2.4", "Encerramento e fecho", 6.0,
             "Registro do encerramento com horário e da convocação de reunião deliberativa ordinária para 11 de novembro de 2026, quarta-feira, às 10 horas; fecho típico de ata (\"E, para constar, eu, ..., Secretário(a), lavrei a presente ata, que, depois de lida e aprovada, será assinada pelo Presidente e publicada...\")."),
        ],
        "padrao": [
            "COMISSÃO DE EDUCAÇÃO — 57.ª Legislatura — 4.ª Sessão Legislativa Ordinária",
            "ATA DA 32.ª REUNIÃO DELIBERATIVA EXTRAORDINÁRIA, REALIZADA EM 10 DE NOVEMBRO DE 2026",
            "Às quatorze horas e doze minutos do dia dez de novembro de dois mil e vinte e seis, no Plenário 10 do Anexo II da Câmara dos Deputados, reuniu-se a Comissão de Educação, sob a presidência do Deputado Paulo Rezende. Havendo número regimental, o Presidente declarou abertos os trabalhos. ATA: Não havendo pedido de leitura, foi submetida a votos e aprovada a ata da reunião anterior, cujas cópias haviam sido distribuídas aos membros.",
            "ORDEM DO DIA: Item 1 — Projeto de Lei n.º 1.234, de 2026, do Deputado Ivo Matos, que \"institui a semana nacional de leitura nas escolas públicas\". Relatora: Deputada Lúcia Prado. Parecer: pela aprovação, com emenda que fixa a realização da semana na semana do dia 18 de abril, Dia Nacional do Livro Infantil. Discutiu a matéria o Deputado Carlos Nunes, que registrou voto favorável e sugeriu ao autor a inclusão das escolas privadas. Encerrada a discussão, foi aprovado o parecer, contra o voto do Deputado Rui Teles. Item 2 — Requerimento n.º 45, de 2026, da Deputada Ana Leme, que \"requer a realização de audiência pública para debater a evasão escolar no ensino médio\". Aprovado.",
            "ENCERRAMENTO: Nada mais havendo a tratar, o Presidente encerrou os trabalhos às quatorze horas e quarenta minutos, antes convocando reunião deliberativa ordinária para o dia onze de novembro, quarta-feira, às dez horas. E, para constar, eu, ____________, Secretário, lavrei a presente ata, que, depois de lida e aprovada, será assinada pelo Presidente e publicada no Diário da Câmara dos Deputados.",
        ],
    },
}
