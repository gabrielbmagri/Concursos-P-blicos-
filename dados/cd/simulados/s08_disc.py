# Simulado 8 — Prova discursiva (P3): 2 questões (15 pontos, até 20 linhas) e 1 peça técnica (30 pontos, até 50 linhas).
# Cada aspecto: (código, descrição, valor máximo, o que se espera).
# Peça deste simulado: sumário de vários pronunciamentos do Grande Expediente (S1: pronunciamento; S2: ata sucinta; S3: debate com aparte; S4: sumário de sessão; S5: ata circunstanciada; S6: revisão de saída do ASR; S7: discurso com citação e documento).

DISC = {
    "questoes": [
        {
            "n": 1,
            "titulo": "Questão 1",
            "linhas": 20,
            "valor": 15,
            "motivador": [
                "Os modelos de inteligência artificial que geram textos e transcrições são treinados com enormes volumes de material, boa parte dele protegido por direitos autorais. Ao mesmo tempo, os parlamentos produzem diariamente horas de áudio e milhares de páginas de texto revisado, material valioso para treinar sistemas de reconhecimento de fala.",
                "Texto inédito, escrito para este simulado.",
            ],
            "comando": "Considerando que o fragmento de texto acima tem caráter unicamente motivador, redija um texto dissertativo acerca do uso de inteligência artificial generativa no registro parlamentar e das questões de autoria e de dados que ele suscita. Ao elaborar seu texto, aborde os seguintes aspectos:",
            "topicos": [
                "a autoria do texto publicado quando a primeira versão é produzida por sistema automático;",
                "o regime jurídico dos discursos parlamentares e das gravações das sessões quanto à reprodução e ao uso por terceiros;",
                "os cuidados institucionais na contratação e no uso de ferramentas de IA generativa pelo serviço de registro.",
            ],
            "aspectos": [
                ("2.1", "Apresentação e estrutura textuais: legibilidade, respeito às margens e indicação de parágrafos", 1.5,
                 "Texto dissertativo em parágrafos, com introdução breve, desenvolvimento dos três tópicos e fechamento."),
                ("2.2.1", "Autoria e responsabilidade", 4.5,
                 "A Lei n.º 9.610/1998 considera autor a pessoa física criadora (art. 11); texto gerado exclusivamente por máquina não se enquadra facilmente como obra protegida. No registro, o discurso é do orador; o texto editado é produto do serviço, que responde pela fidelidade. A saída do sistema é rascunho: a versão publicada passa por revisão humana, e a responsabilidade institucional permanece com o serviço de registro (e não com o fornecedor ou com a ferramenta)."),
                ("2.2.2", "Regime dos discursos e das gravações", 4.5,
                 "A lei permite a reprodução, na imprensa, de discursos pronunciados em reuniões públicas (art. 46, I, b), o que ampara a publicação dos debates; as sessões são, em regra, públicas, e o registro integra a transparência e a memória institucional. Isso não equivale a cessão irrestrita para treinamento comercial: o uso das gravações e transcrições por terceiros pode ser regulado em contrato e em política institucional (dados abertos, licença, finalidade). Há exceções: reuniões reservadas ou secretas e dados pessoais sensíveis (LGPD)."),
                ("2.2.3", "Cuidados institucionais", 4.5,
                 "Citar ao menos TRÊS: conhecer a origem dos dados de treinamento do sistema contratado; cláusulas sobre uso, retenção e reutilização das gravações da Casa pelo fornecedor; vedação de inserir conteúdo reservado ou dados sensíveis em ferramentas externas sem autorização; avaliação de desempenho (WER, inclusive por grupos de falantes) antes da adoção; revisão humana obrigatória e conferência de sumários (risco de alucinação e de fluência enganosa); rastreabilidade e controle de versões; capacitação dos servidores; diretrizes institucionais de uso de IA."),
            ],
            "padrao": [
                "A adoção de inteligência artificial generativa no registro parlamentar acelera a produção do texto, mas não transfere à máquina a autoria nem a responsabilidade pelo que se publica.",
                "A Lei de Direitos Autorais considera autor a pessoa física criadora da obra, o que dificulta reconhecer como obra protegida o texto produzido exclusivamente por máquina. No registro, o discurso pertence ao orador, e a versão publicada resulta do trabalho do serviço de registro, que revisa a saída do sistema e responde por sua fidelidade. A transcrição automática é, portanto, rascunho, e não texto final.",
                "Quanto aos discursos, a própria lei permite sua reprodução quando pronunciados em reuniões públicas, o que fundamenta a publicação dos debates. Essa publicidade, porém, não significa que o fornecedor de um sistema possa usar livremente as gravações da Casa para treinar produtos comerciais. Além disso, reuniões reservadas e dados pessoais sensíveis exigem proteção específica, nos termos da LGPD.",
                "Por isso, a instituição deve exigir transparência sobre os dados de treinamento dos sistemas contratados, prever em contrato as condições de uso e de retenção de suas gravações, proibir a inserção de conteúdo reservado em ferramentas externas, avaliar o desempenho dos sistemas antes de adotá-los e manter a revisão humana obrigatória, inclusive dos sumários gerados automaticamente.",
                "Assim, a IA generativa pode ser aliada do registro, desde que usada sob regras claras e sob controle de quem responde pelo texto publicado.",
            ],
        },
        {
            "n": 2,
            "titulo": "Questão 2",
            "linhas": 20,
            "valor": 15,
            "motivador": [
                "A comissão parlamentar de inquérito é instrumento de investigação do Poder Legislativo. Sua criação e seus poderes têm assento constitucional, e o Supremo Tribunal Federal construiu, ao longo dos anos, jurisprudência sobre os limites de sua atuação.",
                "Texto inédito, escrito para este simulado.",
            ],
            "comando": "Considerando que o fragmento de texto acima tem caráter unicamente motivador, redija um texto dissertativo acerca das comissões parlamentares de inquérito. Ao elaborar seu texto, aborde os seguintes aspectos:",
            "topicos": [
                "os requisitos constitucionais para a criação de CPI e a natureza dessa prerrogativa;",
                "os poderes de investigação próprios das autoridades judiciais e os limites impostos pela reserva de jurisdição;",
                "os direitos do investigado e da testemunha perante a CPI.",
            ],
            "aspectos": [
                ("2.1", "Apresentação e estrutura textuais: legibilidade, respeito às margens e indicação de parágrafos", 1.5,
                 "Texto dissertativo em parágrafos, com introdução breve, desenvolvimento dos três tópicos e fechamento."),
                ("2.2.1", "Requisitos e direito da minoria", 4.5,
                 "CF, art. 58, § 3º: requerimento de um terço dos membros da Casa (ou de cada Casa, no caso de CPMI), apuração de fato determinado e prazo certo. Preenchidos os requisitos, a criação é direito da minoria parlamentar: o STF entende que a maioria ou o Presidente da Casa não podem frustrá-la (por exemplo, deixando de indicar membros). Conclusões encaminhadas ao Ministério Público para promover a responsabilidade civil ou criminal; a CPI não julga nem aplica penas."),
                ("2.2.2", "Poderes e reserva de jurisdição", 4.5,
                 "Poderes de investigação próprios das autoridades judiciais: pode, por decisão fundamentada do colegiado, quebrar sigilo bancário, fiscal e de dados telefônicos (registros), convocar testemunhas e investigados, requisitar documentos e determinar diligências. Não pode, por reserva de jurisdição: decretar interceptação telefônica, determinar busca e apreensão domiciliar, decretar prisão (salvo flagrante), indisponibilidade de bens ou proibição de ausentar-se do país. Exige-se fundamentação e pertinência com o fato determinado."),
                ("2.2.3", "Direitos do depoente", 4.5,
                 "Direito ao silêncio e a não se autoincriminar (CF, art. 5º, LXIII; STF); assistência por advogado, que pode intervir para preservar direitos; testemunha tem o dever de comparecer e de dizer a verdade, mas pode silenciar sobre fatos que a incriminem; sigilo profissional preservado; tratamento respeitoso. Abusos são corrigidos pelo STF por mandado de segurança ou habeas corpus quando a CPI é do Congresso ou de suas Casas."),
            ],
            "padrao": [
                "A comissão parlamentar de inquérito é instrumento de fiscalização do Legislativo, com poderes amplos, mas limitados pela Constituição e pela jurisprudência do Supremo Tribunal Federal.",
                "Para ser criada, a CPI exige requerimento de um terço dos membros da Casa, apuração de fato determinado e prazo certo (art. 58, § 3º). Atendidos esses requisitos, sua instalação é direito da minoria parlamentar, que não pode ser frustrado pela maioria nem pelo Presidente da Casa. A comissão não julga: suas conclusões são encaminhadas ao Ministério Público.",
                "A CPI tem poderes de investigação próprios das autoridades judiciais. Pode, por decisão fundamentada do colegiado, quebrar sigilos bancário, fiscal e de registros telefônicos, convocar depoentes e requisitar documentos. Não pode, contudo, praticar atos sujeitos à reserva de jurisdição, como interceptação telefônica, busca e apreensão domiciliar e prisão, salvo em flagrante.",
                "O depoente conserva direitos fundamentais. Tem direito ao silêncio quanto a fatos que possam incriminá-lo e à assistência de advogado. A testemunha deve comparecer e dizer a verdade, ressalvado o que a incrimine e o sigilo profissional. Eventuais abusos podem ser corrigidos pelo STF.",
                "Desse modo, a CPI concilia a força investigativa do Parlamento com as garantias individuais.",
            ],
        },
    ],
    "peca": {
        "titulo": "Peça técnica",
        "linhas": 50,
        "valor": 30,
        "motivador": [
            "Trechos de quatro pronunciamentos proferidos no Grande Expediente da sessão deliberativa de 15 de dezembro de 2026 (nomes, partidos e dados fictícios). Os textos já foram editados; falta o sumário da sessão.",
            "O SR. RENATO FALCÃO (PSR-MT) — Sr. Presidente, venho a esta tribuna para registrar a gravidade da estiagem no Estado de Mato Grosso, que já atinge 47 Municípios. Os reservatórios estão abaixo de 20% da capacidade. Por isso apresentei a Indicação n.º 1.210, de 2026, que sugere ao Poder Executivo a liberação de recursos emergenciais para a construção de cisternas e a contratação de carros-pipa. Peço o apoio dos colegas da bancada.",
            "A SRA. LÚCIA PRADO (PDN-BA) — Sr. Presidente, quero homenagear os 50 anos da Universidade Estadual de Feira de Santana, que formou milhares de professores para o interior da Bahia. Ao mesmo tempo, lamento o corte de 15% no orçamento das universidades estaduais anunciado pelo governo estadual, que considero um erro grave. Defendo a aprovação do Projeto de Lei n.º 3.877, de 2026, que cria fundo de apoio às universidades estaduais.",
            "O SR. JORGE MATTOS (PLC-RS) — Sr. Presidente, a reforma tributária precisa ser regulamentada com cuidado. O setor de serviços, que emprega a maioria dos trabalhadores do Rio Grande do Sul, pode ser prejudicado pela alíquota proposta. Discordo da posição do Relator e apresentarei emendas ao Projeto de Lei Complementar n.º 88, de 2026, para criar regime de transição de 10 anos para esse setor.",
            "O SR. ANTÔNIO REGO (PSR-PE) — Sr. Presidente, quero registrar a inauguração, ontem, do Hospital Regional do Agreste, em Caruaru, com 200 leitos. Agradeço ao Ministério da Saúde e ao Governo de Pernambuco. Mas é preciso dizer: falta pessoal. Cobro a realização de concurso público para médicos e enfermeiros e a contratação imediata dos aprovados.",
        ],
        "comando": "Na condição de analista legislativo responsável pelo registro e pela redação dos debates, elabore o sumário dos pronunciamentos do Grande Expediente, para publicação no Diário da Câmara dos Deputados. Cada entrada deve identificar o orador no padrão adotado e sintetizar, em frase nominal ou em período curto e impessoal, os temas, as posições e as propostas do pronunciamento. Em seguida, redija parágrafo de até dez linhas justificando os critérios adotados na elaboração do sumário.",
        "topicos": [
            "identificação padronizada de cada orador e ordem dos pronunciamentos;",
            "seleção dos temas, das posições e das propostas, sem omissões relevantes nem acréscimos;",
            "linguagem impessoal, concisa e conforme a norma-padrão, com padronização de proposições, entes e números;",
            "justificativa dos critérios de sumarização.",
        ],
        "aspectos": [
            ("2.1", "Apresentação e estrutura: legibilidade, margens, uma entrada por orador e justificativa separada", 2.0,
             "Título (ex.: \"GRANDE EXPEDIENTE\" ou \"SUMÁRIO\"); quatro entradas na ordem dos pronunciamentos, cada uma iniciada pela identificação do orador; parágrafo de justificativa destacado ao final."),
            ("2.2.1", "Identificação e ordem", 4.0,
             "\"RENATO FALCÃO (PSR-MT)\", \"LÚCIA PRADO (PDN-BA)\", \"JORGE MATTOS (PLC-RS)\", \"ANTÔNIO REGO (PSR-PE)\", na ordem em que falaram, com travessão ou hífen separando o nome do resumo; sem \"O SR.\"/\"A SRA.\" na entrada (ou padrão uniforme, se mantido)."),
            ("2.2.2", "Fidelidade e seleção", 10.0,
             "Falcão: gravidade da estiagem em Mato Grosso; apresentação da Indicação n.º 1.210, de 2026, sobre liberação de recursos emergenciais para cisternas e carros-pipa. Prado: homenagem aos 50 anos da Universidade Estadual de Feira de Santana; crítica ao corte no orçamento das universidades estaduais baianas; defesa da aprovação do PL n.º 3.877, de 2026 (fundo de apoio). Mattos: preocupação com efeitos da regulamentação da reforma tributária sobre o setor de serviços; discordância do Relator; anúncio de emendas ao PLP n.º 88, de 2026, para regime de transição de dez anos. Rego: registro da inauguração do Hospital Regional do Agreste, em Caruaru; agradecimentos; cobrança de concurso para médicos e enfermeiros. Penalizar: omissão de proposição ou proposta; troca de posição (ex.: Mattos \"apoia\" o Relator); juízos do redator (\"importante\", \"brilhante\"); detalhes acessórios em excesso (números que não estruturam o argumento)."),
            ("2.2.3", "Linguagem e padronização", 7.0,
             "Frases nominais ou impessoais (\"Gravidade da...\", \"Defesa da...\", \"Apelo por...\"), sem primeira pessoa; verbos/nomes que marcam a posição (\"crítica\", \"defesa\", \"cobrança\", \"anúncio\", \"homenagem\"); proposições no padrão (\"Indicação n.º 1.210, de 2026\"; \"Projeto de Lei n.º 3.877, de 2026\"; \"Projeto de Lei Complementar n.º 88, de 2026\"); nomes de entes por extenso (\"Estado de Mato Grosso\", \"Município de Caruaru\" ou \"Caruaru, Estado de Pernambuco\"); concisão (duas a quatro linhas por entrada)."),
            ("2.2.4", "Justificativa dos critérios", 7.0,
             "Explicar que o sumário: identifica o orador e a ordem; registra tema, posição e propostas (sobretudo proposições citadas e pedidos concretos); usa linguagem impessoal e nominal, sem opinião do redator nem acréscimos; omite saudações, agradecimentos protocolares e dados acessórios, salvo quando estruturam o argumento; serve para localizar e recuperar o conteúdo dos debates (indexação, pesquisa), razão pela qual exige fidelidade e padronização."),
        ],
        "padrao": [
            "GRANDE EXPEDIENTE",
            "RENATO FALCÃO (PSR-MT) – Gravidade da estiagem no Estado de Mato Grosso. Apresentação, pelo orador, da Indicação n.º 1.210, de 2026, sobre a liberação, pelo Poder Executivo, de recursos emergenciais para a construção de cisternas e a contratação de carros-pipa.",
            "LÚCIA PRADO (PDN-BA) – Homenagem à Universidade Estadual de Feira de Santana, Estado da Bahia, pelo transcurso do cinquentenário de fundação. Crítica ao corte no orçamento das universidades estaduais baianas. Defesa da aprovação do Projeto de Lei n.º 3.877, de 2026, sobre a criação de fundo de apoio às universidades estaduais.",
            "JORGE MATTOS (PLC-RS) – Preocupação com os efeitos da regulamentação da reforma tributária sobre o setor de serviços no Estado do Rio Grande do Sul. Discordância da posição do Relator. Anúncio de apresentação de emendas ao Projeto de Lei Complementar n.º 88, de 2026, para a criação de regime de transição de dez anos para o setor.",
            "ANTÔNIO REGO (PSR-PE) – Inauguração do Hospital Regional do Agreste, no Município de Caruaru, Estado de Pernambuco. Agradecimento ao Ministério da Saúde e ao Governo estadual. Reivindicação de realização de concurso público para médicos e enfermeiros e de contratação dos aprovados.",
            "Justificativa: O sumário permite localizar rapidamente o conteúdo dos pronunciamentos e, por isso, deve ser fiel, conciso e padronizado. Cada entrada identifica o orador, com partido e unidade da Federação, na ordem em que falou, e registra o tema, a posição assumida e as propostas concretas, especialmente as proposições citadas. Adotaram-se frases nominais e impessoais, sem opinião do redator. Foram omitidos o pedido de apoio aos colegas e números acessórios, que não alteram o conteúdo essencial; mantiveram-se, porém, as discordâncias e cobranças, pois definem a posição de cada orador.",
        ],
    },
}
