# Simulado 9 — Prova discursiva (P3): 2 questões (15 pontos, até 20 linhas) e 1 peça técnica (30 pontos, até 50 linhas).
# Cada aspecto: (código, descrição, valor máximo, o que se espera).
# Peça deste simulado: ata de reunião deliberativa de comissão com votação nominal (S2 ata sucinta; S5 ata circunstanciada de audiência; S8 sumário de pronunciamentos).

DISC = {
    "questoes": [
        {
            "n": 1,
            "titulo": "Questão 1",
            "linhas": 20,
            "valor": 15,
            "motivador": [
                "Entre a saída bruta de um sistema de reconhecimento de fala e o texto que se publica há uma etapa decisiva: a normalização. Nela, números falados por extenso tornam-se algarismos, siglas são grafadas segundo convenções e as hesitações típicas da fala são tratadas conforme o tipo de transcrição desejado.",
                "Texto inédito, escrito para este simulado.",
            ],
            "comando": "Considerando que o fragmento de texto acima tem caráter unicamente motivador, redija um texto dissertativo acerca da normalização de transcrições no registro parlamentar. Ao elaborar seu texto, aborde os seguintes aspectos:",
            "topicos": [
                "a distinção entre transcrição literal e transcrição editada, com a finalidade de cada uma;",
                "os elementos que são objeto de normalização no texto parlamentar, com exemplos;",
                "os limites da normalização e os riscos de sua automação.",
            ],
            "aspectos": [
                ("2.1", "Apresentação e estrutura textuais: legibilidade, respeito às margens e indicação de parágrafos", 1.5,
                 "Texto dissertativo em parágrafos, com introdução breve, desenvolvimento dos três tópicos e fechamento."),
                ("2.2.1", "Literal × editada", 4.5,
                 "Literal (verbatim): preserva tudo o que foi dito, inclusive hesitações, reformulações, repetições e marcas de oralidade; útil a pesquisas linguísticas, perícias, processos judiciais. Editada: elimina marcas de oralidade que nada acrescentam, ajusta a sintaxe à norma escrita, padroniza formas, preservando conteúdo, sentido e estilo do orador; é o modelo dos registros parlamentares (Diário, notas taquigráficas), voltados à leitura e à memória institucional."),
                ("2.2.2", "Objetos de normalização", 4.5,
                 "Citar ao menos QUATRO com exemplo: números e valores (\"dois vírgula três bi\" → \"2,3 bilhões\"); datas e horas; siglas e nomes de órgãos (\"CCJ\" × forma por extenso conforme o manual); proposições (\"Projeto de Lei n.º 1.234, de 2026\"); nomes de parlamentares e partidos (conferência); formas de tratamento (\"V.Exa.\"); hesitações (\"é...\", \"né\") e repetições involuntárias; contrações (\"pra\" → \"para\"); pontuação, maiúsculas e paragrafação; marcação de eventos (palmas, apartes, trecho ininteligível)."),
                ("2.2.3", "Limites e riscos", 4.5,
                 "Limites: não alterar conteúdo, números, posições, ênfases nem estilo; preservar repetições enfáticas, expressões características e citações; não corrigir dados do orador. Riscos da automação: número que muda de valor, sigla expandida errada, nome trocado, repetição enfática eliminada, reescrita por sinônimos feita por modelo generativo, erros plausíveis que passam na leitura. Salvaguardas: regras documentadas em manual, revisão humana com escuta do áudio, trilha de auditoria das alterações."),
            ],
            "padrao": [
                "A normalização transforma a saída bruta da transcrição em texto apto à publicação e depende, antes de tudo, do tipo de transcrição que se pretende produzir.",
                "Na transcrição literal, preserva-se tudo o que foi dito, inclusive hesitações e reformulações, o que interessa a pesquisas linguísticas ou a perícias. Na transcrição editada, modelo adotado nos registros parlamentares, eliminam-se as marcas da oralidade que nada acrescentam ao conteúdo e ajusta-se o texto à norma escrita, preservados o sentido e o estilo do orador.",
                "No texto parlamentar, normalizam-se, por exemplo, números e valores (\"dois vírgula três bi\" passa a \"2,3 bilhões\"), datas, siglas, a referência a proposições (\"Projeto de Lei n.º 1.234, de 2026\"), os nomes de parlamentares e partidos, as formas de tratamento e contrações como \"pra\". Também se retiram hesitações como \"é...\" e repetições involuntárias e se pontua o texto.",
                "A normalização, contudo, tem limites: não pode alterar números, posições ou ênfases do orador nem corrigir dados que ele tenha apresentado. Quando automatizada, pode mudar o valor de um número, expandir errado uma sigla ou eliminar repetição enfática. Por isso, as regras devem estar documentadas em manual, as alterações devem ser rastreáveis e o resultado deve ser revisado com escuta do áudio.",
                "Assim, a normalização é instrumento de clareza, e não de reescrita do discurso.",
            ],
        },
        {
            "n": 2,
            "titulo": "Questão 2",
            "linhas": 20,
            "valor": 15,
            "motivador": [
                "O sistema partidário brasileiro passou, nas últimas décadas, por sucessivas reformas, voltadas a reduzir a fragmentação partidária e a fortalecer o vínculo entre eleitor, candidato e partido.",
                "Texto inédito, escrito para este simulado.",
            ],
            "comando": "Considerando que o fragmento de texto acima tem caráter unicamente motivador, redija um texto dissertativo acerca dos partidos políticos no Brasil. Ao elaborar seu texto, aborde os seguintes aspectos:",
            "topicos": [
                "o regime constitucional dos partidos políticos (liberdade de criação, natureza jurídica e autonomia);",
                "as medidas adotadas para reduzir a fragmentação partidária (vedação de coligações nas eleições proporcionais, cláusula de desempenho e federações);",
                "a fidelidade partidária e seus efeitos sobre o mandato.",
            ],
            "aspectos": [
                ("2.1", "Apresentação e estrutura textuais: legibilidade, respeito às margens e indicação de parágrafos", 1.5,
                 "Texto dissertativo em parágrafos, com introdução breve, desenvolvimento dos três tópicos e fechamento."),
                ("2.2.1", "Regime constitucional", 4.5,
                 "CF, art. 17: livre criação, fusão, incorporação e extinção, resguardados soberania nacional, regime democrático, pluripartidarismo e direitos fundamentais; caráter nacional; proibição de recursos de entidade ou governo estrangeiro; prestação de contas à Justiça Eleitoral; funcionamento parlamentar conforme a lei. Pessoa jurídica de direito privado, com registro do estatuto no TSE (§ 2º). Autonomia para definir estrutura interna, organização e funcionamento (§ 1º). Vedada organização paramilitar (§ 4º)."),
                ("2.2.2", "Redução da fragmentação", 4.5,
                 "EC n.º 97/2017: vedação de coligações nas eleições proporcionais (a partir de 2020); cláusula de desempenho progressiva (§ 3º): acesso ao fundo partidário e ao tempo de rádio e TV condicionado a percentual mínimo de votos válidos para a Câmara, distribuídos em um terço das UFs, ou eleição de número mínimo de deputados. Lei n.º 14.208/2021: federações partidárias, que atuam como um só partido em todo o país e exigem permanência mínima de quatro anos (diferem das coligações, que eram efêmeras). Efeito esperado: redução do número de partidos com representação."),
                ("2.2.3", "Fidelidade partidária", 4.5,
                 "Entendimento do STF/TSE (2007) e Lei n.º 9.096/1995, art. 22-A: nos cargos proporcionais, o mandato pertence ao partido; desfiliação sem justa causa acarreta perda do mandato. Justas causas: mudança substancial ou desvio reiterado do programa, grave discriminação pessoal, janela partidária (30 dias antes do prazo de filiação, no fim do mandato). EC n.º 111/2021: perda do mandato também afastada quando houver anuência do partido. Nos cargos majoritários, o STF afastou a perda (ADI 5.081). Efeito: fortalece o vínculo partidário e a coesão das bancadas."),
            ],
            "padrao": [
                "Os partidos políticos são peças centrais da democracia representativa brasileira e têm sido objeto de reformas destinadas a dar-lhes maior consistência.",
                "A Constituição assegura a livre criação, fusão, incorporação e extinção de partidos, resguardados a soberania nacional, o regime democrático, o pluripartidarismo e os direitos fundamentais. Os partidos são pessoas jurídicas de direito privado, registram seus estatutos no TSE, devem ter caráter nacional e prestar contas à Justiça Eleitoral, e gozam de autonomia para definir sua organização interna.",
                "Para reduzir a fragmentação, a Emenda Constitucional n.º 97/2017 vedou as coligações nas eleições proporcionais e instituiu a cláusula de desempenho, que condiciona o acesso ao fundo partidário e à propaganda gratuita a votação mínima para a Câmara ou à eleição de número mínimo de deputados. Em 2021, criaram-se as federações partidárias, que atuam como um só partido e exigem permanência mínima de quatro anos.",
                "Quanto à fidelidade, entende-se que, nos cargos proporcionais, o mandato pertence ao partido, de modo que a desfiliação sem justa causa acarreta sua perda. Admitem-se justas causas, como desvio do programa partidário, grave discriminação pessoal e a janela partidária. Nos cargos majoritários, a perda não se aplica.",
                "Essas medidas buscam partidos mais fortes e um sistema menos fragmentado.",
            ],
        },
    ],
    "peca": {
        "titulo": "Peça técnica",
        "linhas": 50,
        "valor": 30,
        "motivador": [
            "Anotações do analista sobre a reunião deliberativa extraordinária da Comissão de Agricultura, Pecuária, Abastecimento e Desenvolvimento Rural, realizada em 16 de dezembro de 2026, no Plenário 6 do Anexo II (nomes, partidos e dados fictícios).",
            "Abertura às 10h05 pelo Presidente, Deputado Marcos Teles. Lista de presença: 22 membros titulares (composição: 40). Ata da reunião anterior: dispensada a leitura a pedido do Deputado Rui Andrade; aprovada sem observações. Expediente: ofício do Ministério da Agricultura e Pecuária com resposta ao Requerimento de Informação n.º 410, de 2026.",
            "Item 1 da pauta: Projeto de Lei n.º 4.120, de 2026 (do Deputado Paulo Siqueira), que institui programa de seguro rural para agricultores familiares. Relatora: Deputada Ana Beltrão. Parecer: pela aprovação, com substitutivo. Discussão: falaram os Deputados Rui Andrade (contra) e Sônia Paes (a favor). Encerrada a discussão. Votação simbólica: parecer aprovado. Pedido de verificação pelo Deputado Rui Andrade, com apoiamento regimental. Votação nominal: SIM 15, NÃO 6, abstenção 1 (Deputado Hugo Lessa). Total 22. Parecer aprovado. Declaração de voto por escrito do Deputado Rui Andrade, entregue à Mesa.",
            "Item 2: Requerimento n.º 77, de 2026 (da Deputada Sônia Paes), de audiência pública para debater a estiagem no Nordeste. Aprovado sem discussão.",
            "Item 3: Projeto de Lei n.º 2.555, de 2025. Retirado de pauta a pedido do Relator, Deputado Hugo Lessa.",
            "Encerramento às 11h40. Convocada reunião deliberativa ordinária para 17 de dezembro, às 10h.",
        ],
        "comando": "Na condição de analista legislativo, elabore a ata da reunião, em forma sucinta, para publicação no Diário da Câmara dos Deputados, registrando de forma clara o resultado da votação nominal. Em seguida, em parágrafo de até oito linhas, explique por que a reunião passou da votação simbólica à nominal e que informações sobre a votação nominal devem constar da ata.",
        "topicos": [
            "estrutura e elementos obrigatórios da ata (identificação da reunião, abertura, presenças, ata anterior, expediente, ordem do dia, encerramento);",
            "registro fiel e conciso das deliberações, com o resultado da votação nominal;",
            "linguagem impessoal, tempo verbal adequado e padronização de nomes, proposições e horários;",
            "explicação da verificação de votação e do conteúdo do registro nominal.",
        ],
        "aspectos": [
            ("2.1", "Apresentação e estrutura: legibilidade, margens, ata em parágrafo(s) corrido(s) e explicação separada", 2.0,
             "Título da ata com nome da comissão, natureza e número/data da reunião; texto corrido (ou em blocos, conforme padrão), sem rasuras; parágrafo explicativo destacado ao final."),
            ("2.2.1", "Elementos obrigatórios", 7.0,
             "Data, hora (\"às dez horas e cinco minutos\" ou \"10h05\", padronizado), local (Plenário 6 do Anexo II), natureza (reunião deliberativa extraordinária); presidência; registro de presença (vinte e dois membros, ou lista conforme padrão); ata anterior (dispensada a leitura a requerimento do Deputado Rui Andrade, aprovada); expediente (ofício do MAPA em resposta ao RIC n.º 410/2026); ordem do dia com os três itens; encerramento com hora e convocação da próxima reunião."),
            ("2.2.2", "Deliberações e votação nominal", 9.0,
             "Item 1: identificação do PL n.º 4.120/2026, autor, ementa resumida, relatora, parecer pela aprovação com substitutivo; discussão (Deputados Rui Andrade e Sônia Paes); aprovação simbólica; verificação requerida pelo Deputado Rui Andrade, com apoiamento; resultado nominal (quinze votos SIM, seis NÃO, uma abstenção; total vinte e dois); aprovado o parecer; declaração de voto escrita do Deputado Rui Andrade (registrar que foi encaminhada à Mesa/publicação). Item 2: aprovação do Requerimento n.º 77/2026 (audiência sobre estiagem). Item 3: retirada de pauta a pedido do Relator. Penalizar: troca de números, omissão da verificação, juízos de valor."),
            ("2.2.3", "Linguagem e padronização", 6.0,
             "Pretérito perfeito ou presente narrativo uniforme; impessoalidade; \"Deputado\"/\"Deputada\" por extenso; proposições no padrão; números por extenso ou algarismos conforme o padrão adotado, de forma coerente; sem abreviações não padronizadas; concisão própria da ata sucinta."),
            ("2.2.4", "Explicação", 6.0,
             "Votação simbólica é a regra; havendo dúvida ou pedido de verificação com apoiamento regimental, procede-se à votação nominal (RICD, art. 185, §§ 1º a 3º, aplicável às comissões por analogia/art. 57). A ata deve registrar quem requereu a verificação, o resultado numérico (votos SIM, NÃO, abstenções e total), o resultado da deliberação e, conforme o padrão, a relação nominal dos votantes (em lista anexa ou no corpo da ata), além de declarações de voto."),
        ],
        "padrao": [
            "COMISSÃO DE AGRICULTURA, PECUÁRIA, ABASTECIMENTO E DESENVOLVIMENTO RURAL — ATA DA REUNIÃO DELIBERATIVA EXTRAORDINÁRIA REALIZADA EM 16 DE DEZEMBRO DE 2026",
            "Às dez horas e cinco minutos do dia dezesseis de dezembro de dois mil e vinte e seis, no Plenário 6 do Anexo II da Câmara dos Deputados, reuniu-se a Comissão de Agricultura, Pecuária, Abastecimento e Desenvolvimento Rural, sob a presidência do Deputado Marcos Teles. Registraram presença vinte e dois membros titulares, conforme lista de presença. ATA: a requerimento do Deputado Rui Andrade, foi dispensada a leitura da ata da reunião anterior, que foi aprovada sem observações. EXPEDIENTE: ofício do Ministério da Agricultura e Pecuária em resposta ao Requerimento de Informação n.º 410, de 2026.",
            "ORDEM DO DIA: 1) Projeto de Lei n.º 4.120, de 2026, do Deputado Paulo Siqueira, que institui programa de seguro rural para agricultores familiares. Relatora: Deputada Ana Beltrão. Parecer: pela aprovação, com substitutivo. Discutiram a matéria os Deputados Rui Andrade e Sônia Paes. Encerrada a discussão, o parecer foi aprovado em votação simbólica. A requerimento do Deputado Rui Andrade, com apoiamento regimental, procedeu-se à verificação, pelo processo nominal, que confirmou a aprovação do parecer por quinze votos favoráveis e seis contrários, com uma abstenção, num total de vinte e dois votantes. O Deputado Rui Andrade encaminhou à Mesa declaração de voto por escrito. 2) Requerimento n.º 77, de 2026, da Deputada Sônia Paes, que solicita a realização de audiência pública para debater a estiagem no Nordeste. Aprovado. 3) Projeto de Lei n.º 2.555, de 2025. Retirado de pauta a pedido do Relator, Deputado Hugo Lessa.",
            "ENCERRAMENTO: nada mais havendo a tratar, o Presidente encerrou a reunião às onze horas e quarenta minutos, antes convocando reunião deliberativa ordinária para o dia dezessete de dezembro, às dez horas.",
            "Explicação: A votação simbólica é a regra. Como o Deputado Rui Andrade pediu verificação do resultado, com o apoiamento exigido pelo Regimento, a votação foi repetida pelo processo nominal, em que cada voto é identificado. A ata deve registrar quem requereu a verificação, o número de votos favoráveis, contrários e de abstenções, o total de votantes e o resultado final. Conforme o padrão da Casa, a relação nominal dos votantes pode constar do corpo da ata ou de lista anexa. Também se registram as declarações de voto apresentadas.",
        ],
    },
}
