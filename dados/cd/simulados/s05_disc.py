# Simulado 5 — Prova discursiva (P3): 2 questões (15 pontos, até 20 linhas) e 1 peça técnica (30 pontos, até 50 linhas).
# Cada aspecto: (código, descrição, valor máximo, o que se espera).
# Peça deste simulado: ata circunstanciada de audiência pública (S1: pronunciamento; S2: ata sucinta; S3: debate com aparte; S4: sumário de sessão).

DISC = {
    "questoes": [
        {
            "n": 1,
            "titulo": "Questão 1",
            "linhas": 20,
            "valor": 15,
            "motivador": [
                "Art. 5º Para os fins desta Lei, considera-se: I – dado pessoal: informação relacionada a pessoa natural identificada ou identificável; II – dado pessoal sensível: dado pessoal sobre origem racial ou étnica, convicção religiosa, opinião política, filiação a sindicato ou a organização de caráter religioso, filosófico ou político, dado referente à saúde ou à vida sexual, dado genético ou biométrico, quando vinculado a uma pessoa natural.",
                "Lei n.º 13.709/2018 (Lei Geral de Proteção de Dados Pessoais).",
            ],
            "comando": "Considerando que o fragmento de texto acima tem caráter unicamente motivador, redija um texto dissertativo acerca da proteção de dados pessoais na transcrição de reuniões e sessões parlamentares com apoio de sistemas de reconhecimento automático de fala. Ao elaborar seu texto, aborde os seguintes aspectos:",
            "topicos": [
                "por que a gravação e a transcrição de falas envolvem tratamento de dados pessoais, inclusive sensíveis;",
                "a conciliação entre a publicidade dos trabalhos legislativos e a proteção de dados;",
                "duas medidas técnicas ou organizacionais de proteção de dados aplicáveis ao fluxo de transcrição.",
            ],
            "aspectos": [
                ("2.1", "Apresentação e estrutura textuais: legibilidade, respeito às margens e indicação de parágrafos", 1.5,
                 "Texto dissertativo em parágrafos, com introdução breve, desenvolvimento dos três tópicos e fechamento."),
                ("2.2.1", "Dados pessoais na transcrição", 4.5,
                 "Explicar que a voz e o conteúdo da fala identificam ou tornam identificável a pessoa natural (dado pessoal); que a voz usada para identificar alguém pode ser dado biométrico; que depoentes, convidados e parlamentares podem mencionar dados sensíveis próprios ou de terceiros (saúde, religião, opinião política etc.); que gravar, transcrever, armazenar, publicar e enviar o áudio a fornecedor são operações de tratamento."),
                ("2.2.2", "Publicidade × proteção de dados", 4.5,
                 "Reconhecer que a publicidade é a regra no Legislativo (CF, art. 37; sessões públicas) e que a LGPD admite o tratamento pelo poder público para cumprir obrigação legal e executar suas competências (arts. 7º e 23), sem depender de consentimento; que a proteção se dá por finalidade, necessidade e adequação: publica-se o que é necessário ao registro dos debates, observando-se o sigilo das sessões e reuniões reservadas e a proteção de terceiros não participantes; mencionar a LAI (informação pessoal com acesso restrito) ou o regime das sessões secretas como exemplo."),
                ("2.2.3", "Medidas de proteção", 4.5,
                 "Apresentar DUAS entre: execução do modelo de ASR em infraestrutura própria ou contratos que vedem o uso dos áudios para treinamento e definam local e prazo de armazenamento; criptografia em trânsito e em repouso; controle de acesso por perfil e registro de acessos (logs); proibição de enviar áudio de reuniões reservadas a serviços externos; política de retenção e descarte dos arquivos intermediários; anonimização ou supressão de dados de terceiros quando não necessários ao registro, mediante decisão da autoridade competente; capacitação dos servidores e orientações de uso de IA."),
            ],
            "padrao": [
                "Gravar e transcrever uma reunião parlamentar é tratar dados pessoais. A voz e o conteúdo da fala identificam quem fala, e a voz, quando usada para reconhecer alguém, pode ser dado biométrico. Além disso, parlamentares, convidados e depoentes mencionam, com frequência, informações sensíveis, como dados de saúde, convicções religiosas ou opiniões políticas, próprias ou de terceiros. Cada etapa do fluxo — gravação, envio do áudio ao sistema de reconhecimento, armazenamento, revisão e publicação — é uma operação de tratamento sujeita à Lei Geral de Proteção de Dados Pessoais.",
                "Isso não significa sigilo generalizado. A publicidade é a regra no Parlamento, e a própria LGPD autoriza o poder público a tratar dados para cumprir obrigações legais e executar suas competências, sem depender de consentimento. O equilíbrio vem dos princípios da finalidade e da necessidade: publica-se o que integra o registro dos debates e resguarda-se o que a lei protege, como o conteúdo de reuniões reservadas e informações de terceiros que não participam da sessão.",
                "Na prática, duas medidas são centrais. A primeira é técnica: executar o reconhecimento de fala em servidores próprios ou, quando houver fornecedor externo, exigir em contrato a proibição de uso dos áudios para treinamento, a criptografia e prazos de descarte. A segunda é organizacional: controlar o acesso aos arquivos por perfil, registrar os acessos e vedar o envio de áudios de reuniões reservadas a serviços externos. Assim, a tecnologia acelera o registro sem expor quem fala.",
            ],
        },
        {
            "n": 2,
            "titulo": "Questão 2",
            "linhas": 20,
            "valor": 15,
            "motivador": [
                "O Brasil é o único país que, além de combinar a proporcionalidade, o multipartidarismo e o \"presidencialismo imperial\", organiza o Executivo com base em grandes coalizões. A esse traço peculiar da institucionalidade concreta brasileira chamarei, à falta de melhor nome, \"presidencialismo de coalizão\".",
                "S. Abranches. Presidencialismo de coalizão: o dilema institucional brasileiro. Dados, v. 31, n. 1, 1988, p. 21-22 (com adaptações).",
            ],
            "comando": "Considerando que o fragmento de texto acima tem caráter unicamente motivador, redija um texto dissertativo acerca do presidencialismo de coalizão no Brasil. Ao elaborar seu texto, aborde os seguintes aspectos:",
            "topicos": [
                "o conceito de presidencialismo de coalizão e os fatores institucionais que levam à sua formação;",
                "dois instrumentos de que o Presidente da República dispõe para formar e manter a base de apoio no Congresso Nacional;",
                "um risco ou crítica associado a esse arranjo e um argumento em favor de sua capacidade de produzir governabilidade.",
            ],
            "aspectos": [
                ("2.1", "Apresentação e estrutura textuais: legibilidade, respeito às margens e indicação de parágrafos", 1.5,
                 "Texto dissertativo em parágrafos, com introdução, desenvolvimento dos três tópicos e conclusão breve."),
                ("2.2.1", "Conceito e fatores", 4.5,
                 "Definir o presidencialismo de coalizão como arranjo em que o Presidente, cujo partido raramente detém maioria no Congresso, forma o governo com base em coalizão multipartidária, distribuindo ministérios e cargos. Fatores: presidencialismo, representação proporcional de lista aberta, multipartidarismo (fragmentação) e federalismo, que tornam improvável a maioria unipartidária."),
                ("2.2.2", "Instrumentos do Presidente", 4.5,
                 "Citar DOIS entre: distribuição de ministérios e cargos aos partidos da base; medidas provisórias; iniciativa privativa e pedido de urgência constitucional; poder de veto; controle da execução orçamentária (liberação de emendas, com a ressalva das emendas impositivas); articulação com os líderes partidários e o Colégio de Líderes, que centralizam os trabalhos legislativos (Figueiredo e Limongi)."),
                ("2.2.3", "Crítica e defesa", 4.5,
                 "Risco ou crítica (UM): fragilidade das coalizões heterogêneas e crises quando a base se desfaz (Abranches: \"dilema institucional\"; impeachments); custo de manutenção da base (fisiologismo, troca de cargos e verbas); diluição da responsabilidade política perante o eleitor; fortalecimento do Congresso na execução orçamentária reduzindo a capacidade de coordenação do Executivo. Defesa (UM): taxas elevadas de aprovação da agenda do Executivo; centralização dos trabalhos nos líderes e na Mesa, que produz disciplina partidária (Figueiredo e Limongi); possibilidade de incluir diferentes forças políticas e regiões no governo, à semelhança das democracias consensuais."),
            ],
            "padrao": [
                "A expressão presidencialismo de coalizão, cunhada por Sérgio Abranches em 1988, designa o arranjo em que o Presidente da República governa com o apoio de uma coalizão de vários partidos, à qual distribui ministérios e cargos. O fenômeno decorre da combinação de presidencialismo, representação proporcional, multipartidarismo e federalismo: nesse quadro, o partido do Presidente raramente conquista sozinho a maioria das cadeiras, e a governabilidade depende de alianças.",
                "Para formar e manter sua base, o Presidente dispõe de instrumentos relevantes. O primeiro é a distribuição de ministérios e de cargos aos partidos aliados, que passam a participar do governo. O segundo são os poderes legislativos do Executivo, como a edição de medidas provisórias e o pedido de urgência constitucional, que lhe permitem influir na agenda do Congresso e negociar com os líderes partidários.",
                "O arranjo é alvo de críticas. Coalizões heterogêneas são instáveis e exigem negociação permanente, o que pode estimular práticas fisiológicas e dificultar a identificação de responsabilidades pelo eleitor. Por outro lado, estudos como os de Figueiredo e Limongi mostram que a centralização dos trabalhos legislativos nos líderes partidários produz disciplina e altas taxas de aprovação da agenda do Executivo, o que indica que o modelo, apesar de seus custos, é capaz de gerar governabilidade.",
            ],
        },
    ],
    "peca": {
        "titulo": "Peça técnica",
        "linhas": 50,
        "valor": 30,
        "motivador": [
            "Anotações e transcrição literal de trechos da reunião de audiência pública da Comissão de Agricultura (nomes e dados fictícios):",
            "Data: 2 de dezembro de 2026. Local: Anexo II, plenário 6. Abertura às 10h12, pela Presidente da Comissão, Deputada Teresa Lins. Requerimento que deu origem à audiência: Requerimento n.º 45/2026, do Deputado Caio Rezende. Tema: acesso das mulheres agricultoras ao crédito rural (Projeto de Lei n.º 2.210, de 2026). Presentes os Deputados Teresa Lins, Caio Rezende, Bento Sales e Marta Quintela.",
            "A SRA. PRESIDENTE (Deputada Teresa Lins) — Declaro aberta a reunião. Esta audiência atende ao Requerimento quarenta e cinco, do Deputado Caio Rezende. Cada convidado terá quinze minutos. Convido à mesa a Sra. Rosa Amaral, da Associação das Agricultoras de Lagoa Seca, e o Sr. Fábio Nery, Diretor de Crédito do Ministério da Agricultura.",
            "A SRA. ROSA AMARAL — [Exposição: relatou que o crédito costuma ser concedido em nome do marido; pediu que o projeto garanta o crédito também em nome da mulher.]",
            "O SR. FÁBIO NERY — Bom dia. Olha, os dados do ministério mostram que só vinte e oito por cento dos contratos do Pronaf, no ano passado, foram pra mulheres. Vinte e oito por cento. O ministério apoia o projeto, mas a gente sugere que a exigência de cotitularidade seja opcional, pra não travar os contratos que já estão em andamento.",
            "O SR. CAIO REZENDE — Presidente, eu queria perguntar ao Sr. Fábio: quanto tempo o banco leva pra adaptar o sistema se o projeto for aprovado?",
            "O SR. FÁBIO NERY — Os bancos falam em seis meses, mais ou menos seis meses.",
            "A SRA. MARTA QUINTELA — Só pra registrar, Presidente: eu vou apresentar uma emenda no projeto pra que a regra valha só pros contratos novos. Aí resolve a preocupação do ministério.",
            "O SR. BENTO SALES — Presidente, eu tenho que ir pra outra comissão, mas deixo registrado o meu apoio ao projeto.",
            "A SRA. PRESIDENTE (Deputada Teresa Lins) — Agradeço aos convidados. Nada mais havendo a tratar, declaro encerrada a reunião. São onze horas e quarenta minutos.",
        ],
        "comando": "Na condição de analista legislativo responsável pelo registro e pela redação, elabore, com base nas anotações e na transcrição acima, a ata circunstanciada da reunião, para publicação. Ao elaborar sua peça, observe os seguintes aspectos:",
        "topicos": [
            "elementos de abertura da ata: identificação da comissão e da reunião, data, horário, local, presidência, presenças e objeto da audiência;",
            "registro circunstanciado, em discurso indireto, das exposições e das intervenções, com indicação de cada orador e de suas propostas, sem acréscimos nem omissões;",
            "linguagem impessoal, norma-padrão, eliminação das marcas da oralidade e padronização de números, siglas, proposições e formas de tratamento;",
            "encerramento com o horário e a fórmula de lavratura da ata.",
        ],
        "aspectos": [
            ("2.1", "Apresentação e estrutura: texto corrido, sem rasuras nem espaços em branco, com abertura, desenvolvimento e encerramento", 2.0,
             "Ata em texto contínuo (sem parágrafos que permitam inserções, ou com parágrafos e sem espaços em branco), com título e as três partes."),
            ("2.2.1", "Abertura", 6.0,
             "Comissão de Agricultura; reunião de audiência pública; 2 de dezembro de 2026; 10h12; Anexo II, plenário 6; presidência da Deputada Teresa Lins; presença dos Deputados Caio Rezende, Bento Sales e Marta Quintela; objeto: acesso das mulheres agricultoras ao crédito rural (Projeto de Lei n.º 2.210, de 2026), em atendimento ao Requerimento n.º 45, de 2026, do Deputado Caio Rezende; tempo de 15 minutos para cada convidado; nomes e vínculos dos convidados."),
            ("2.2.2", "Registro circunstanciado e fiel", 12.0,
             "Em discurso indireto e na ordem: exposição de Rosa Amaral (crédito concedido em nome do marido; pedido de garantia do crédito também em nome da mulher); exposição de Fábio Nery (28% dos contratos do Pronaf no ano anterior destinados a mulheres; apoio do Ministério ao projeto; sugestão de cotitularidade opcional para não prejudicar contratos em andamento); pergunta do Deputado Caio Rezende sobre o prazo de adaptação dos sistemas bancários e resposta (cerca de 6 meses, segundo os bancos); anúncio, pela Deputada Marta Quintela, de emenda para aplicar a regra apenas aos contratos novos; manifestação de apoio do Deputado Bento Sales, que se retirou para outra comissão. Troca de números ou de atribuição é erro grave; opinião do redator, desconto."),
            ("2.2.3", "Linguagem e padronização", 6.0,
             "Impessoalidade (\"A Presidente declarou aberta...\", \"O Sr. Fábio Nery informou que...\"); verbos dicendi variados e adequados (relatou, informou, sugeriu, indagou, anunciou); eliminação de \"olha\", repetições (\"vinte e oito por cento\" duas vezes; \"seis meses, mais ou menos seis meses\") e formas reduzidas (\"pra\", \"pros\"); \"28%\", \"6 meses\", \"15 minutos\"; \"Programa Nacional de Fortalecimento da Agricultura Familiar — Pronaf\"; \"Projeto de Lei n.º 2.210, de 2026\"; \"Requerimento n.º 45, de 2026\"; tratamento \"Deputada\", \"Sr.\", \"Sra.\"."),
            ("2.2.4", "Encerramento", 4.0,
             "Agradecimento aos convidados; encerramento às 11h40; fórmula de lavratura (\"E, para constar, eu, [nome], Secretário(a), lavrei a presente ata, que, lida e aprovada, será assinada pela Presidente e publicada no Diário da Câmara dos Deputados\") ou equivalente; menção, se desejar, à gravação ou às notas taquigráficas que integram o registro."),
        ],
        "padrao": [
            "COMISSÃO DE AGRICULTURA — ATA DA REUNIÃO DE AUDIÊNCIA PÚBLICA REALIZADA EM 2 DE DEZEMBRO DE 2026",
            "Às dez horas e doze minutos do dia dois de dezembro de dois mil e vinte e seis, no plenário 6 do Anexo II da Câmara dos Deputados, reuniu-se a Comissão de Agricultura, sob a presidência da Deputada Teresa Lins, para a realização de audiência pública destinada a debater o acesso das mulheres agricultoras ao crédito rural, objeto do Projeto de Lei n.º 2.210, de 2026, em atendimento ao Requerimento n.º 45, de 2026, de autoria do Deputado Caio Rezende. Compareceram os Deputados Teresa Lins, Caio Rezende, Bento Sales e Marta Quintela. ABERTURA: A Presidente declarou aberta a reunião, informou que cada convidado disporia de 15 minutos e convidou à mesa a Sra. Rosa Amaral, representante da Associação das Agricultoras de Lagoa Seca, e o Sr. Fábio Nery, Diretor de Crédito do Ministério da Agricultura. EXPOSIÇÕES: A Sra. Rosa Amaral relatou que o crédito rural costuma ser concedido em nome do marido e solicitou que o projeto assegure a concessão do crédito também em nome da mulher. O Sr. Fábio Nery informou que, no ano anterior, apenas 28% dos contratos do Programa Nacional de Fortalecimento da Agricultura Familiar — Pronaf foram firmados com mulheres; declarou o apoio do Ministério ao projeto e sugeriu que a exigência de cotitularidade seja opcional, a fim de não prejudicar os contratos em andamento. DEBATES: O Deputado Caio Rezende indagou sobre o prazo necessário à adaptação dos sistemas bancários, caso o projeto seja aprovado, e o Sr. Fábio Nery respondeu que os bancos estimam cerca de 6 meses. A Deputada Marta Quintela anunciou a apresentação de emenda ao projeto para que a nova regra se aplique somente aos contratos novos, o que, segundo Sua Excelência, atenderia à preocupação do Ministério. O Deputado Bento Sales registrou seu apoio ao projeto e retirou-se para participar de reunião de outra comissão. ENCERRAMENTO: A Presidente agradeceu aos convidados e, nada mais havendo a tratar, encerrou a reunião às onze horas e quarenta minutos. E, para constar, eu, (nome), Secretário(a), lavrei a presente ata, que, lida e aprovada, será assinada pela Presidente e publicada no Diário da Câmara dos Deputados.",
        ],
    },
}
