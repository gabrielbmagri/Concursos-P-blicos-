# ASR na Câmara: a transição do taquígrafo para Registro e Redação

Base para questões, simulados e discursivas de "Reconhecimento de fala, transcrição e IA" (27 itens por simulado, o 2º maior bloco da P2). Pesquisa de 09/12/2026, só fontes públicas.

## Por que isso muda a cobrança

- O cargo de taquígrafo passou a se chamar **Analista Legislativo – Registro e Redação** em 2023, "para refletir o uso de novas tecnologias" (Gazeta do Povo, 13/03/2026, com dados da Câmara).
- O edital 2026 não traz prova de apanhamento taquigráfico. O conteúdo de ASR cobra o **fluxo humano + IA**: degravação assistida (human in the loop), critérios de revisão, controle de qualidade, normalização, vocabulário parlamentar, LGPD.
- Consequência para as questões: a banca tende a cobrar **o papel do analista diante da máquina** (o que a IA faz, onde erra, por que a revisão humana é obrigatória, como se mede e se controla a qualidade), com texto motivador sobre IA em parlamentos. A parte técnica (espectrograma, end-to-end, CTC) entra no nível conceitual, não matemático.

## O caso da Câmara (fatos para usar)

Fonte A: Silva, Andrade, Jung e Melhorança, "Uso de inteligência artificial para agilizar o processo legislativo", *Agenda Brasileira* nº 10, Câmara dos Deputados, 2025.
Fonte B: Juliana Baldoni Figueiredo (diretora do Departamento de Registro Oficial e Redação Parlamentar), apresentação na ParlAmericas, 17/04/2026.
Fonte C: Gazeta do Povo, "IA avança, mas Câmara, Senado e STF ainda mantêm taquígrafos", 13/03/2026.

- Transcrição automática na Câmara desde 2015; ferramentas de IA desde 2022 (C). Primeira adesão via Azure/Microsoft em 2023; motor atual Whisper large-v3 desde 2026; contratação via Serpro (B).
- Fluxo em 4 etapas (B): entrada do áudio (captura das sessões) → ASR (Whisper) → retorno do texto ao **Escriba** (sistema interno) → **redação final humana** pelos analistas de registro e redação.
- Duas modalidades (A): nuvem, dedicada ao departamento de registro; e modelo local em GPU para as demais áreas (comunicação, Comissão de Disciplina), que também serve de **reserva** quando a nuvem cai.
- Whisper é propenso a **alucinação** em trechos ruidosos ou com silêncio longo (palavras repetidas ou não ditas). O Escriba **detecta repetição excessiva** e pede nova transcrição ao **Azure Speech**, que é "menos correto, porém mais consistente ao longo do áudio"; por segredo comercial, não se conhece seu funcionamento interno (A).
- Whisper usa **espectrograma de mel** (transformação logarítmica que imita a percepção humana) e foi treinado em várias tarefas (transcrição, tradução, identificação de idioma etc.) em mais de cem línguas (A).
- Números (B): **WER médio de 25%** (precisão média de cerca de 75%); variação de **8% a 50%** conforme o contexto (comissão ou Plenário, número de membros, fase da sessão, audiência pública, início ou fim da sessão legislativa); cerca de **2 min 10 s** para transcrever um trecho de **4 min**; **produtividade cerca de 20% maior** mesmo com menos pessoal; menor tempo de entrega.
- Erros novos (B): mudanças indesejadas no texto, contrações, repetições, alucinações; problema da **diarização**.
- Viés (B): **WER maior para vozes femininas** (Tatman, 2017; Koenecke et al., 2020), por sub-representação nos dados de treino, timbre e prosódia, debates acalorados. Erros sistemáticos em **nomes próprios**.
- Mitigação (B): **revisão humana obrigatória em todo texto**; **roteiros e retrancas** contra erros em nomes próprios; **listas lexicais e vocabulários do domínio legislativo** (pós-processamento); manutenção da redação humana como **salvaguarda da fé pública**.
- Papel do taquígrafo (A): continua na **linha de frente** para registrar falas **não captadas pelos microfones**; a retaguarda recebe da máquina só um **esboço inicial**, inaceitável sem revisão para o padrão da Casa; a IA permite cobrir **mais comissões e reuniões**, em atenção à **transparência e à publicidade**.
- Próximos passos (B): pós-processamento com listas lexicais e adaptação ao domínio legislativo (já iniciado); busca **RAG** no acervo de discursos; **geração automática de atas** no padrão da Câmara.
- Volume (C, fev./2025 a jan./2026): 3.355 h de registro de debates, 3.033 h de redação final, 16.844 discursos de Plenário, 878 reuniões de comissão. Departamento com 111 servidores, 83 analistas de Registro e Redação. As notas com redação final saem em até 2 dias úteis.
- Exemplo de erro citado (C): "o deputado foi interpelado no avião" virou "o deputado foi atropelado no avião" (ruído, falas simultâneas, ambiguidade).

## Outros parlamentos (ParlAmericas, 17/04/2026)

- Câmara dos Comuns do Canadá: critérios de escolha (precisão, custo, suporte bilíngue sem depender da interpretação, reprocessamento sob demanda, **implantação local** para soberania dos dados e **sessões secretas**). Prova de conceito × realidade: o desempenho varia, a edição humana continua, há diferenças entre debates e comissões. Frase-síntese: **"A IA não substitui o trabalho – ela muda o local onde o trabalho acontece."**
- Argentina (Direção-Geral de Taquígrafos): ferramentas individuais; revisão humana para incluir os **nomes dos oradores**, corrigir erros e registrar **elementos não verbais** (ex.: votação por levantamento de mãos). Cenário ideal: áudio de qualidade, segmentação automática (10 min para taquígrafos, 30 min para revisores), filtros de palavras, reconhecimento de voz para identificar oradores, IA treinada em linguagem parlamentar. Riscos: áudio ruim, erros que alteram o sentido, sobreposição de vozes, sotaque, mistura de idiomas. Conclusão: a IA **não automatiza a fé pública**, potencializa a função.

## Como usar nas questões

- Texto motivador adaptado das fontes A e B (citar "Internet: <...> (com adaptações)", como faz a Cebraspe).
- Situações hipotéticas do dia a dia do analista: trecho com WER alto, alucinação em silêncio, nome de deputado errado, aparte fora do microfone, sobreposição de vozes, dado pessoal numa audiência, sessão secreta.
- Pegadinhas típicas: "a IA substitui a revisão", "WER baixo garante fidelidade", "a máquina identifica os oradores sem erro", "precisão = 100% − WER sempre" (WER pode passar de 100% por causa das inserções), "lista lexical = retreinar o modelo".
