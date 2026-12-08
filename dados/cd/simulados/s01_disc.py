# Simulado 1 — Prova discursiva (P3): 2 questões (15 pontos, até 20 linhas) e 1 peça técnica (30 pontos, até 50 linhas).
# Cada aspecto: (código, descrição, valor máximo, o que se espera).

DISC = {
    "questoes": [
        {
            "n": 1,
            "titulo": "Questão 1",
            "linhas": 20,
            "valor": 15,
            "motivador": [
                "Parlamentos de diversos países passaram a empregar sistemas de reconhecimento automático de fala na produção dos registros de suas sessões. Relatos de experiência apontam ganhos expressivos de produtividade, mas também casos em que nomes de parlamentares, números de proposições e falas sobrepostas foram transcritos de forma equivocada — e, em alguns episódios, em que o sistema produziu trechos que não haviam sido pronunciados.",
            ],
            "comando": "Considerando que o fragmento de texto acima tem caráter unicamente motivador, redija um texto dissertativo acerca do emprego de sistemas de reconhecimento automático de fala (ASR) na elaboração do registro das sessões da Câmara dos Deputados. Ao elaborar seu texto, aborde os seguintes aspectos:",
            "topicos": [
                "limitações dos sistemas de ASR na transcrição de sessões plenárias, com dois exemplos;",
                "o modelo human in the loop e o papel do revisor no fluxo de produção;",
                "dois indicadores ou mecanismos de controle de qualidade da transcrição.",
            ],
            "aspectos": [
                ("2.1", "Apresentação e estrutura textuais: legibilidade, respeito às margens e indicação de parágrafos", 1.5,
                 "Texto dissertativo em parágrafos, com introdução, desenvolvimento dos três tópicos e conclusão breve."),
                ("2.2.1", "Limitações dos sistemas de ASR, com dois exemplos", 4.5,
                 "Espera-se que o candidato reconheça que o ASR erra em situações típicas do plenário e cite DOIS exemplos entre: nomes próprios e siglas fora do vocabulário; fala sobreposta (apartes, tumulto) e dificuldade de diarização; ruído e problemas de microfone; sotaques e fala espontânea; números, datas e referências normativas; ausência ou erro de pontuação e capitalização; alucinações de modelos generativos em trechos de silêncio ou ruído; ironia e contexto. Nota máxima: dois exemplos corretos e explicados. Um exemplo, ou dois sem explicação: metade."),
                ("2.2.2", "Human in the loop e papel do revisor", 4.5,
                 "Explicar que a máquina gera a primeira versão e o profissional revisa, corrige e valida o texto, conferindo-o com o áudio, padronizando nomes, números e formatação, garantindo fidelidade ao conteúdo e estilo do orador e a adequação à norma-padrão. Mencionar que as correções humanas retroalimentam o sistema (vocabulário, adaptação do modelo de linguagem) e que a responsabilidade final pelo registro oficial é humana. Nota máxima: papel do revisor + retroalimentação ou responsabilidade."),
                ("2.2.3", "Dois indicadores ou mecanismos de controle de qualidade", 4.5,
                 "Citar e explicar DOIS entre: taxa de erro de palavras (WER) medida em amostras revisadas; taxa de erro de diarização (DER); auditoria por amostragem; dupla revisão de trechos críticos; checklists e manuais de padronização; glossários e listas de nomes; prazos e metas de qualidade em SLA; acompanhamento por orador, tipo de sessão ou período. Nota máxima: dois mecanismos corretos e explicados."),
            ],
            "padrao": [
                "Os sistemas de reconhecimento automático de fala transformaram a escala da transcrição, mas apresentam limitações relevantes no ambiente parlamentar. Nomes de parlamentares, siglas e números de proposições muitas vezes não constam do vocabulário do modelo e são transcritos de forma errada. Além disso, apartes e falas simultâneas dificultam a diarização, de modo que trechos são atribuídos ao orador errado ou simplesmente omitidos. Modelos generativos podem, ainda, inserir frases inexistentes em momentos de silêncio ou ruído.",
                "Por isso, adota-se o modelo human in the loop: o sistema produz a primeira versão, e o revisor a confere com o áudio, corrige erros, padroniza a identificação dos oradores, os números e as referências normativas e adapta a fala à modalidade escrita, preservando o conteúdo e o estilo do orador. A responsabilidade pelo texto oficial permanece humana, e as correções feitas pelos revisores alimentam a melhoria do próprio sistema, por exemplo, com listas de vocabulário e adaptação do modelo de linguagem.",
                "A qualidade deve ser acompanhada por indicadores objetivos. A taxa de erro de palavras (WER), calculada em amostras revisadas, permite medir o desempenho do sistema ao longo do tempo e por tipo de sessão. Já auditorias por amostragem, com base em manual de padronização, verificam se o texto final respeita as normas da Casa. Com esse equilíbrio entre automação e revisão, ganha-se agilidade sem perder a fidelidade que se exige do registro do debate público.",
            ],
        },
        {
            "n": 2,
            "titulo": "Questão 2",
            "linhas": 20,
            "valor": 15,
            "motivador": [
                "A Lei Complementar n.º 95/1998, que regulamenta o parágrafo único do art. 59 da Constituição Federal, dispõe sobre a elaboração, a redação, a alteração e a consolidação das leis. Seu propósito é assegurar que os textos normativos sejam claros, precisos e logicamente organizados, de modo a facilitar sua compreensão e aplicação.",
            ],
            "comando": "Considerando que o texto acima tem caráter unicamente motivador, redija um texto dissertativo acerca da estruturação e da alteração das leis, conforme a Lei Complementar n.º 95/1998. Em seu texto, aborde os seguintes aspectos:",
            "topicos": [
                "as três partes básicas em que se estrutura a lei e o que compõe cada uma delas;",
                "as regras de articulação e de numeração dos dispositivos (artigos, parágrafos, incisos, alíneas e itens);",
                "as formas de alteração da lei e as regras aplicáveis ao acréscimo de dispositivos novos.",
            ],
            "aspectos": [
                ("2.1", "Apresentação e estrutura textuais: legibilidade, respeito às margens e indicação de parágrafos", 1.5,
                 "Texto dissertativo em parágrafos, com introdução, desenvolvimento dos três tópicos e conclusão breve."),
                ("2.2.1", "Estrutura da lei (art. 3º)", 4.5,
                 "Parte preliminar: epígrafe, ementa, preâmbulo, enunciado do objeto e indicação do âmbito de aplicação. Parte normativa: normas de conteúdo substantivo relacionadas com a matéria regulada. Parte final: medidas necessárias à implementação, disposições transitórias (se for o caso), cláusula de vigência e cláusula de revogação (quando couber). Nota máxima: as três partes com seus elementos principais."),
                ("2.2.2", "Articulação e numeração (art. 10)", 4.5,
                 "O artigo é a unidade básica, indicado por \"Art.\", com numeração ordinal até o nono e cardinal a partir do décimo. Artigos desdobram-se em parágrafos ou incisos; parágrafos em incisos; incisos em alíneas; alíneas em itens. Parágrafo: sinal §, ordinal até o nono e cardinal depois; \"Parágrafo único\" por extenso quando houver só um. Incisos: algarismos romanos; alíneas: letras minúsculas; itens: algarismos arábicos. Nota máxima: hierarquia + forma de numeração de cada unidade."),
                ("2.2.3", "Alteração da lei (art. 12)", 4.5,
                 "A alteração faz-se por reprodução integral em novo texto (alteração considerável), por revogação parcial ou por substituição ou acréscimo no próprio texto. É vedada a renumeração de artigos e de unidades superiores; o acréscimo usa o número do artigo anterior seguido de letras maiúsculas (art. 5º-A). É vedado aproveitar o número de dispositivo revogado, vetado ou declarado inconstitucional. O artigo modificado é identificado com \"(NR)\" ao final. Nota máxima: formas de alteração + vedação de renumeração com letras maiúsculas + NR ou vedação de aproveitamento."),
            ],
            "padrao": [
                "A Lei Complementar n.º 95/1998 estabelece que a lei se estrutura em três partes. A parte preliminar compreende a epígrafe, a ementa, o preâmbulo, o enunciado do objeto e a indicação do âmbito de aplicação. A parte normativa contém as normas de conteúdo substantivo relacionadas com a matéria regulada. A parte final reúne as medidas necessárias à implementação dessas normas, as disposições transitórias, quando for o caso, e as cláusulas de vigência e de revogação.",
                "Quanto à articulação, o artigo é a unidade básica, indicado pela abreviatura \"Art.\", com numeração ordinal até o nono e cardinal a partir do décimo. Os artigos desdobram-se em parágrafos ou incisos; os parágrafos, em incisos; os incisos, em alíneas; e as alíneas, em itens. Os parágrafos são indicados pelo sinal \"§\", e, quando houver apenas um, emprega-se a expressão \"Parágrafo único\". Os incisos são grafados em algarismos romanos, as alíneas em letras minúsculas e os itens em algarismos arábicos.",
                "A alteração da lei pode dar-se por reprodução integral em novo texto, quando for considerável, por revogação parcial ou por substituição ou acréscimo de dispositivos no próprio texto. Nesse último caso, é vedada a renumeração de artigos, devendo o dispositivo novo receber o número do anterior seguido de letra maiúscula, como em \"art. 5º-A\". Também é vedado aproveitar o número de dispositivo revogado ou vetado, e o artigo alterado deve ser identificado com a expressão \"(NR)\".",
            ],
        },
    ],
    "peca": {
        "titulo": "Peça técnica",
        "linhas": 50,
        "valor": 30,
        "motivador": [
            "Transcrição literal de pronunciamento proferido no Pequeno Expediente de sessão deliberativa da Câmara dos Deputados (nome do orador e dados fictícios):",
            "O SR. JOÃO ALVES (Bloco/PARTIDO-UF) — Sr. Presidente, Sras. e Srs. Deputados, bom, eu... eu quero hoje trazer aqui um tema que, que me preocupa muito, que é a questão da acessibilidade nos serviços públicos digitais. Hoje, né, quase tudo é feito pelo celular: marcar consulta, pedir benefício, emitir documento. Só que, Sr. Presidente, tem muita gente que fica de fora. Os dado do IBGE mostra que, que mais de dezoito milhões de brasileiros têm algum tipo de deficiência. E muitos desses aplicativo do governo não funciona com leitor de tela, não tem legenda, não tem Libras, nada.",
            "Eu recebi no meu gabinete, semana retrasada, uma senhora cega, dona Maria, de Campina Grande, que não conseguiu pedir o benefício dela porque o aplicativo pedia pra ela clicar numa imagem, tipo aqueles teste de \"não sou robô\", sabe? Ela ficou três meses esperando. Três meses! Isso é inaceitável.",
            "A Lei treze mil cento e quarenta e seis, de dois mil e quinze, a Lei Brasileira de Inclusão, ela já obriga, ela já obriga que os sítios da internet mantidos por órgãos de governo sejam acessíveis. Então não é falta de lei, é falta de cumprimento da lei.",
            "Por isso eu apresentei o projeto de lei, o PL dois mil e oitocentos e noventa e dois, de dois mil e vinte e seis, que estabelece prazo de dezoito meses pros órgãos federais adequarem os aplicativos e prevê que todo serviço digital tenha um canal alternativo de atendimento humano. Peço o apoio dos nobres colegas e peço também, Sr. Presidente, que o meu pronunciamento seja divulgado nos meios de comunicação da Casa.",
            "Muito obrigado.",
        ],
        "comando": "Na condição de analista legislativo responsável pelo registro e pela redação dos debates, elabore, com base na transcrição literal acima, a versão editada do pronunciamento para publicação no Diário da Câmara dos Deputados, seguida de sumário do pronunciamento com até cinco linhas. Ao elaborar sua peça, observe os seguintes aspectos:",
        "topicos": [
            "fidelidade ao conteúdo, aos argumentos, aos dados e ao estilo do orador, sem acréscimos nem omissões de informações;",
            "eliminação das marcas próprias da oralidade e adequação do texto à norma-padrão da língua escrita;",
            "padronização da identificação do orador, das formas de tratamento, dos números, das datas, das siglas e das referências a leis e proposições;",
            "sumário objetivo, impessoal e com até cinco linhas, que permita identificar o tema e a proposta do orador.",
        ],
        "aspectos": [
            ("2.1", "Apresentação e estrutura: legibilidade, margens, paragrafação e separação entre o pronunciamento editado e o sumário", 2.0,
             "Pronunciamento em parágrafos que acompanhem a progressão da fala, seguido do sumário destacado (\"Sumário:\" ou equivalente)."),
            ("2.2.1", "Fidelidade ao conteúdo e ao estilo do orador", 9.0,
             "Manter TODAS as informações: tema (acessibilidade digital), dado do IBGE (mais de 18 milhões de pessoas com deficiência), falhas dos aplicativos (leitor de tela, legenda, Libras), o caso da Sra. Maria, de Campina Grande (três meses de espera por causa de verificação por imagem), a Lei n.º 13.146/2015 (LBI), a tese (falta cumprimento, não lei), o PL n.º 2.892/2026 (prazo de 18 meses e canal alternativo de atendimento humano), o pedido de apoio, o pedido de divulgação e o agradecimento. Preservar a primeira pessoa e a ênfase (\"Três meses!\", \"inaceitável\"). Desconto proporcional a cada omissão, acréscimo ou distorção."),
            ("2.2.2", "Retextualização e norma-padrão", 8.0,
             "Eliminar hesitações e repetições (eu... eu; que, que; ela já obriga, ela já obriga), marcadores conversacionais (bom, né, sabe, tipo) e pronome-cópia (a Lei..., ela). Corrigir concordância (os dados mostram; esses aplicativos não funcionam; aqueles testes) e formas reduzidas (pra → para). Ajustar pontuação. Desconto por marca de oralidade mantida ou erro introduzido."),
            ("2.2.3", "Padronização", 5.0,
             "Identificação do orador no padrão da Casa; \"Sr. Presidente, Sras. e Srs. Deputados\"; Lei n.º 13.146, de 2015; Projeto de Lei n.º 2.892, de 2026; números conforme o manual (18 milhões; 18 meses; três meses); siglas na forma consagrada (IBGE, Libras). Coerência interna das escolhas."),
            ("2.2.4", "Sumário", 6.0,
             "Até cinco linhas, em terceira pessoa, com verbo no presente (\"Defesa da...\", \"Apresentação do...\" ou \"O orador defende...\"), contendo: tema (acessibilidade dos serviços públicos digitais), crítica (descumprimento da LBI) e proposta (PL n.º 2.892, de 2026: prazo e canal humano), com menção ao pedido de divulgação. Sem opinião do redator."),
        ],
        "padrao": [
            "O SR. JOÃO ALVES (Bloco/PARTIDO-UF. Sem revisão do orador.) — Sr. Presidente, Sras. e Srs. Deputados, quero trazer hoje a esta tribuna um tema que muito me preocupa: a acessibilidade nos serviços públicos digitais.",
            "Atualmente, quase tudo é feito pelo celular: marcar consulta, pedir benefício, emitir documento. No entanto, Sr. Presidente, muitas pessoas ficam de fora. Os dados do IBGE mostram que mais de 18 milhões de brasileiros têm algum tipo de deficiência, e muitos aplicativos do Governo não funcionam com leitor de tela, não têm legenda nem tradução em Libras.",
            "Recebi em meu gabinete, há duas semanas, uma senhora cega, a Sra. Maria, de Campina Grande, que não conseguiu pedir seu benefício porque o aplicativo exigia que ela clicasse em uma imagem, como naqueles testes de \"não sou robô\". Ela ficou três meses esperando. Três meses! Isso é inaceitável.",
            "A Lei n.º 13.146, de 2015, a Lei Brasileira de Inclusão, já obriga que os sítios da internet mantidos por órgãos de governo sejam acessíveis. Portanto, não falta lei; falta o cumprimento da lei.",
            "Por isso, apresentei o Projeto de Lei n.º 2.892, de 2026, que estabelece o prazo de 18 meses para que os órgãos federais adequem seus aplicativos e prevê que todo serviço digital tenha um canal alternativo de atendimento humano. Peço o apoio dos nobres colegas e solicito, Sr. Presidente, que meu pronunciamento seja divulgado nos meios de comunicação da Casa.",
            "Muito obrigado.",
            "Sumário: Defesa da acessibilidade dos serviços públicos digitais para pessoas com deficiência. Críticas ao descumprimento da Lei Brasileira de Inclusão por aplicativos do Governo Federal. Apresentação do Projeto de Lei n.º 2.892, de 2026, que fixa prazo de 18 meses para a adequação dos aplicativos federais e exige canal alternativo de atendimento humano. Pedido de divulgação do pronunciamento.",
        ],
    },
}
