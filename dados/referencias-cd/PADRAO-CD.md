# Referências da CD: padrão de cobrança da Câmara dos Deputados

O gatilho é **"monte X com base nas nossas referências da CD"**. Quando o usuário pedir isso, ou pedir questões inéditas, simulado, Anki ou discursiva para a Câmara, estes arquivos são a referência principal. Eles definem o formato, o estilo e a abordagem. O conhecimento geral e os métodos de `painel/FORMATO-QUESTOES.md` e `painel/FORMATO-BARALHOS.md` entram como complemento.

Prova do usuário: Analista Legislativo, especialidade **Registro e Redação**, banca **Cebraspe**, em 17/01/2027. São itens Certo/Errado (certo +1, errado −1, branco 0; 180 itens), mais discursivas e peça técnica (ver `dados/informacoes.json`).

## Inventário

| Arquivo (`provas/` e `texto/`) | Banca, ano | Cargo | O que tem |
|---|---|---|---|
| `2012-cespe-analista-taquigrafo` | CESPE/UnB, 2012 | Analista: Taquígrafo Legislativo, que é o antecessor de Registro e Redação | C/E. Português (texto), RICD (posse, ouvidoria, comissões, sessões, questões de ordem, proposições, votação, ministro em comissão) e RCCN (líderes, sessões conjuntas, votação, veto, orçamento) |
| `2025-cebraspe-basicos` | Cebraspe, 2025 | Nível superior da CD | C/E, itens 1 a 90. Português, lógica (proposições), Direito Administrativo, Administração Pública, gestão e governança |
| `2025-cebraspe-especificos` | Cebraspe, 2025 | Nível superior da CD | C/E, itens 91 a 180. RICD (blocos, atribuições do Presidente e da Mesa, comissões), RCCN, Código de Ética, CF com jurisprudência do STF, processo legislativo e orçamento, Ciência Política com texto motivador, gestão e TI |
| `2026-cebraspe-policia-legislativa-basicos` | Cebraspe, 2026 | Polícia Legislativa | C/E. Português, lógica, CF (organização do Estado, princípios, STF), RICD, Res. 18/2003, Direito Administrativo, TI |
| `2026-cebraspe-policia-legislativa-especificos` | Cebraspe, 2026 | Polícia Legislativa | C/E. Penal, processo penal, criminologia, perícia, direitos humanos, inteligência. Serve só para ver o estilo |
| `2023-fgv-analista-tecnica-legislativa-manha/tarde` | FGV, 2023 | Analista: Técnica Legislativa | Múltipla escolha de 5 opções, com caso (Deputada Maria, Partido Alfa) e "assinale a afirmativa correta". Discursiva sobre RICD (regime de prioridade × preferência). Mostra **o que o órgão cobra**, mas não o formato da banca |
| Simulado Estratégia, 14/11/2026 | Estratégia, banca simulada Cebraspe | **Registro e Redação** (o cargo do usuário) | 180 itens C/E, 2 discursivas e 1 peça técnica. **Não fica no git**, por direito autoral e porque o repositório é público. Está na Biblioteca do painel do usuário (pasta Outros). O padrão dele está descrito abaixo |

Para pesquisar, use os `.txt` de `texto/`. Nas provas Cebraspe, o texto foi extraído coluna por coluna, então o número do item às vezes aparece antes ou depois do enunciado.

## Estrutura da prova do cargo (simulado Registro e Redação)

| Bloco | Itens | Disciplinas |
|---|---|---|
| Conhecimentos Básicos | 1 a 90 | Português, Inglês, Noções de Direito Administrativo, Noções de Administração Pública, Noções de Direito Constitucional (cerca de 13 itens), RICD (cerca de 10), TI e Dados |
| Conhecimentos Específicos | 91 a 180 | Linguística (cerca de 23), Fala, transcrição e IA (cerca de 27), Processo Legislativo e RICD (20), RCCN (10), Ciência Política (10) |
| Discursiva | 2 questões | 15 pontos cada, até 20 linhas (edital 9.1). No simulado: fragmento motivador, 3 aspectos pontuados (4 + 6 + 4) e 1 ponto de apresentação |
| Peça técnica | 1 | 30 pontos, até 50 linhas (edital). No simulado: transcrição literal de discurso a ser editada para os anais (22 pontos) e sumário em até 5 linhas (6 pontos) |

## Como a Cebraspe escreve os itens da CD

1. **Comando que agrupa.** "Julgue os itens a seguir, com base no Regimento Interno da Câmara dos Deputados", seguido de 2 a 5 itens do mesmo tema. Na CF aparece "à luz da jurisprudência do STF" ou "à luz das normas constitucionais vigentes". Na Ciência Política, um texto motivador (trecho de autor ou conceito) e itens sobre ele.
2. **Item autossuficiente**, com uma frase de 2 a 6 linhas e uma única ideia julgável. Há dois tipos:
   - Literal: a letra da norma com uma troca sutil. Exemplo de item certo: o diploma vai à Mesa "até o dia 31 de janeiro do ano de instalação da legislatura" (2012, item 104).
   - Situação hipotética: "Três partidos constituíram Bloco Parlamentar... Nessa situação, ..." (simulado, itens 65 a 74 e 141 a 146). O simulado do cargo usa quase só esse modelo no RICD; as provas reais de 2025 e 2026 usam mais o literal. Misture os dois, com cerca de metade de cada.
3. **Técnicas de erro observadas em prova:**
   - **Troca de órgão ou de autoridade:** Presidente × Mesa × Colégio de Líderes × Corregedoria × Secretaria. Exemplos: "atribuição exclusiva da Mesa" (2025, item 96) e "Corregedoria" no lugar do Departamento de Polícia (2026, item 62).
   - **Troca entre pares de conceitos:** "perdem atribuições, mas não prerrogativas" (2025, item 92; o RICD diz que perdem as duas); prioridade × preferência; diploma × posse; atribuições × prerrogativas.
   - **Quantificador indevido:** "exclusiva", "somente", "todas", "vedada", "sempre", "em qualquer caso".
   - **Número, prazo ou quórum trocado:** número de sessões, dias, frações (3/100, 1/4), "pelo menos 27 senadores", "quatro horas".
   - **Regra virando exceção:** sanção onde a competência é exclusiva do CN (2026, item 58: mudar a sede "com sanção").
   - **Mistura de fontes:** CF × RICD × RCCN × Código de Ética no mesmo bloco (2025, itens 114 a 126). Itens de CF trazem jurisprudência do STF (CPI, imunidade, Mesa estadual).
   - **Consequência trocada:** "permanecerá existindo até o final da legislatura" (o certo é "extingue-se", 2025, item 91).
4. **Itens certos** costumam ser a paráfrase fiel e longa do dispositivo. O item longo e detalhado não é automaticamente certo.
5. Nunca há múltipla escolha na prova. Use ME só como ferramenta de aprendizado no caderno Aprendizado.

## O que o órgão mais cobra (provas e simulado)

- **RICD:**
  - Blocos parlamentares (aparece em 2025, em 2023 FGV e no simulado).
  - Liderança e partido sem liderança (art. 9º, § 4º).
  - Atribuições do Presidente × Mesa.
  - Mesa: eleição, vacância, reuniões.
  - Comissões: poderes, permanentes × especiais.
  - Sessões: preparatórias, solenes, extraordinárias, não deliberativas, secretas; ordem dos trabalhos.
  - Questões de ordem.
  - Proposições: rejeição liminar, devolução, prejudicialidade.
  - Regimes de tramitação: urgência, prioridade, ordinária.
  - Votação: simbólica, nominal, secreta; quando o presidente de comissão vota.
  - Deputados: posse, licença, suplente, vaga com menos de 15 meses.
  - Segurança da Casa e porte de arma.
- **RCCN:**
  - Sessões conjuntas: abertura, duração e prorrogação.
  - Líderes e líder da Minoria.
  - Votação: simbólica × nominal, voto do líder, cômputo separado.
  - Sessões solenes e secretas.
  - Veto, delegação e orçamento.
- **CF:**
  - Poder Legislativo (arts. 44 a 58), com imunidades e CPI à luz do STF.
  - Processo legislativo: iniciativa, urgência constitucional, PEC, MP e reapresentação de projeto rejeitado.
  - Fiscalização e TCU.
  - Orçamento: emendas e limitação de empenho.
  - Princípios fundamentais e organização do Estado.
  - Competências exclusivas do CN × privativas da Câmara.
- **Registro e Redação:**
  - Linguística: fala × escrita, retextualização, discurso direto e indireto, intertextualidade, argumentação (ethos, pathos, logos).
  - Reconhecimento de fala e IA (ASR, humano no circuito, dados). O cargo deixou de ser de taquígrafo em 2023 e a prova cobra o analista diante da máquina: leia `ASR-CONTEXTO.md` (caso real da Câmara: Escriba, Whisper com Azure de reserva, WER, vieses, fé pública) antes de escrever itens de ASR.
  - Padronização de referências normativas.
  - Sumário de discurso.

Use "observado em prova" só para o que está nestes arquivos. O resto é "inferência" ou "possibilidade de cobrança" (regra 11 do FORMATO-QUESTOES).

## Receitas

**Questões inéditas para o banco.** Siga o FORMATO-QUESTOES (arquivo `.txt`, cadernos e comentários que ensinam), com estes ajustes:
- Nos itens CE, use os comandos e as técnicas de erro acima.
- Pelo menos 40% dos itens são situações hipotéticas terminadas em "Nessa situação, ...".
- Integre CF, RICD e RCCN quando o tema permitir.
- No comentário, cite o artigo e diga qual técnica de erro foi usada ("troca de órgão", "quantificador").

**Simulado.**
- Use a estrutura do cargo acima: 180 itens C/E, comandos agrupando de 2 a 5 itens, nota líquida (C − E) e, quando pedido, 2 discursivas e a peça técnica.
- Não repita enunciados de simulados anteriores.

**Anki.**
- Frente: o item C/E no estilo da banca ou a pergunta da distinção (Presidente × Mesa, prazo, quórum).
- Verso: o artigo e a pegadinha usada.

**Discursiva.**
- Modelo Cebraspe: fragmento "de caráter unicamente motivador", "redija um texto dissertativo acerca de...", 3 aspectos numerados com o valor em pontos e 1 ponto de apresentação, em 20 linhas.
- Para o cargo, inclua a peça técnica: transcrição literal com marcas de oralidade (hesitação, repetição, "né", "pra", número de lei citado de forma solta, "(Palmas.)") para virar texto final dos anais e sumário de até 5 linhas.
- Ao corrigir, dê o padrão de resposta por aspecto.
