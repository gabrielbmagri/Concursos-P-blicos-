# Roteiro automático do banco CD

Fila de produção do banco de questões e dos simulados da Câmara. A sessão automática (tarefa agendada) lê este arquivo, pega o próximo item da fila, escreve, valida e publica. Ela também marca aqui o que ficou pronto.

## Como cada rodada trabalha

1. Antes de escrever, leia `dados/referencias-cd/PADRAO-CD.md`, `painel/FORMATO-QUESTOES.md` e um arquivo pronto de `dados/cd/banco/` como modelo de formato.
2. Escreva o próximo item da fila em `dados/cd/banco/<materia>_<assunto>.py`. Use textos e enunciados próprios. Comandos agrupam de 2 a 5 itens, e o comentário cita o artigo e nomeia a técnica de erro.
3. Valide com `python3 dados/cd/montar.py`. Sem ERRO, e Certo entre 35% e 65%.
4. A cada 2 ou 3 arquivos, publique, seguindo o fluxo do CLAUDE.md:
   1. Confira os outros branches com `git fetch --all`.
   2. Rode `python3 painel/build.py`.
   3. Faça o commit.
   4. Faça o deploy.
   5. Dê push em `claude/optimistic-bell-ljp3wh`, `main` e `claude/cronograma-edital-completo`.
5. Marque `[x]` abaixo e atualize a contagem.

## Fila (ordem de prioridade)

Metas: as de Português e Inglês ficam em `META_BANCO` no `montar.py`; nas demais matérias, cerca de 50 itens por assunto.

### Português (meta 360)
- [x] S2-P2a (40)
- [x] S8-P10 (74)
- [x] S7-P9a reescrita I (36)
- [x] S6-P6 colocação pronominal, tempos e modos (26)
- [x] S3-P3 pontuação (22)
- [x] S7-P9b (19)
- [x] S2-P2c (19)
- [x] S5-P5b (19)
- [x] S3-P4a (19)
- [x] S6-P8 (16)
- [x] S2-P2b (15)
- [x] S4-P4b (15)
- [x] S1-P1a (14)
- [x] S1-P1b (14)
- [x] S5-P5a (12)

### Simulado 2
- [x] Simulado 2: P1 + P2, 90 + 90 itens, e a discursiva, com uma peça diferente da do Simulado 1.

### Processo legislativo (cerca de 50 por assunto)
- [x] S1-G1a (46)
- [x] S1-G1b (49)
- [x] S2-G1c
- [x] S2-G2
- [x] S9-G1d
- [x] S9-G1e
- [x] S3-G4a
- [x] S3-G4b (60)
- [x] S3-G4c (46)
- [x] S4-G6a (49)
- [x] S5-G6b (47)
- [x] S5-G6c (45)
- [x] S5-G6d (43)
- [x] S6-G6e (47)
- [x] S6-G6f (43)
- [x] S6-G6g (42)
- [x] S7-G10a (43)
- [x] S7-G10b (42)

### Inglês (meta 360)
Textos em inglês. S1/S4/S7-ING têm 44 itens cada; os demais têm 38.
- [x] S1-ING (44)
- [x] S2-ING (38)
- [x] S3-ING (38)
- [x] S4-ING (44)
- [x] S5-ING (38)
- [x] S6-ING (38)
- [x] S7-ING (44)
- [x] S8-ING (38)
- [x] S9-ING (38)

### Reconhecimento de fala, transcrição e IA (ASR, cerca de 50 por assunto)
- [x] S4-F1a ASR: fundamentos, modelos end-to-end, LLMs multimodais de áudio
- [x] S5-F1b diarização, português do Brasil e ferramentas
- [x] S7-F2a degravação e revisão de transcrições
- [x] S8-F2b pós-processamento de transcrições
- [x] S9-F3 IA no parlamento, LGPD, direitos autorais e segurança em pipelines


### Linguística (LIN)
- [x] S1-L1a signo linguístico I
- [x] S1-L1b signo II: referente, referência, sentido, denotação e conotação
- [x] S2-L2a categorias semânticas I
- [x] S2-L2b categorias semânticas II: aspecto e papéis semânticos
- [x] S3-L3 leitura e interpretação
- [x] S3-L4 semântica lexical e formação de palavras
- [x] S4-L5a teoria da enunciação
- [x] S4-L5b análise do discurso
- [x] S5-L6a gêneros e tipos textuais
- [x] S5-L6b intertextualidade, retextualização e paráfrase
- [x] S6-L7a variação linguística
- [x] S6-L7b oralidade × escrita, normas e gramáticas
- [x] S7-L8 funções da linguagem, retórica e oratória parlamentar
- [x] S7-L9a comunicações oficiais I
- [x] S8-L9b comunicações oficiais II
- [x] S8-L10 noções de lógica
- [x] S9-L11a LC 95/1998 I (arts. 1 a 11)
- [x] S9-L11b LC 95/1998 II (arts. 12 a 19)


### Direito Administrativo e Administração Pública (ADM)
- [x] S1-A1 Estado, governo, princípios e organização administrativa
- [x] S1-A2a ato administrativo I
- [x] S2-A2b ato administrativo II e parecer
- [x] S2-A3 poderes administrativos
- [x] S3-A4a Lei 8.112 arts. 2 a 39
- [x] S3-A4b Lei 8.112 arts. 40 a 115
- [x] S4-A5a Lei 8.112 arts. 116 a 142
- [x] S4-A5b PAD (arts. 143 a 182)
- [x] S5-A6 Lei 9.784/1999
- [x] S5-A7 responsabilidade civil do Estado
- [x] S6-A8 improbidade (Lei 8.429)
- [x] S6-A9 Lei 14.133 I
- [x] S7-A10 Lei 14.133 II
- [x] S7-A11 governança (Decreto 9.203)
- [x] S8-A12 LAI e LGPD


### TI e dados (TI)
- [x] S1-T4 IA, dados e visualização
- [x] S2-T1a Office 365 I
- [x] S5-T1b Excel
- [x] S8-T2 redes, internet e comunicação
- [x] S8-T3 segurança da informação


### Direito Constitucional (CON)
- [x] S1-K1 princípios fundamentais e direitos sociais
- [x] S1-K8 Poder Legislativo e estatuto dos parlamentares
- [x] S2-K2a art. 5.º I
- [x] S3-K2b remédios constitucionais
- [x] S3-K7 administração pública na CF
- [x] S4-K5 direitos políticos e partidos
- [x] S5-K6a organização político-administrativa
- [x] S6-K6b competências e intervenção
- [x] S7-K4 nacionalidade


### Regimento Interno e Regimento Comum, P1 (RI)
- [x] S2-G3a RICD arts. 1 a 12
- [x] S2-G3b RICD arts. 13 a 24
- [x] S4-G5a RICD arts. 65 a 79
- [x] S4-G5b RICD arts. 80 a 94
- [x] S7-G9 RICD arts. 226 a 251 e 262 a 273
- [x] S8-G10c Regimento Comum, Título I e Título IV (até o art. 103)


### Reforço por relevância (pedido de 08/12/2026, antes de CP)
Português: os 5 assuntos que somam ~77% da prova tinham só 55% do banco. Inglês: o usuário não tem afinidade; só o que cai e dá para aprender a tempo (compreensão, tempos verbais, conectivos, referência). Nada de idioms raros.
- [x] S8-P10 reforço: interpretação, tipologia e inferência (+70; por_p10c.py 36 e por_p10d.py 34)
- [x] S2-P2a2 termos da oração (+35; por_p2a2.py)
- [x] S7-P9a2 reescrita I, substituição e sentido (+35; por_p9a2.py)
- [x] S6-P6b colocação pronominal, tempos e modos (+20) e S3-P3b pontuação (+20)
- [x] S4-ING2 compreensão em textos de parlamento, tecnologia e governo (+30; ing_s4b.py, A="S4-ING")
- [x] S7-ING2 compreensão: ideia central, detalhe, inferência (+20; ing_s7b.py, A="S7-ING")
- [x] S5-ING2 gramática que muda o sentido: tempos, modais, conectivos (+20; ing_s5b.py, A="S5-ING")

### Ciência Política (CP)
Metas por relevância (≈300, não 500): CP1 60 (2 arquivos), CP3 50 (2 arquivos), CP2 35, CP4a 25, CP4b 30, CP8 30, CP5a 20, CP5b 15, CP6 20, CP7 15. Formato da prova de 2025: texto motivador (conceito ou autor) e itens de nível alto, com autores clássicos (Dahl, Linz, Sartori, Lijphart, Abranches, Duverger, Weber, Bobbio, Montesquieu).
- [x] S1-CP1 regimes, sistemas e formas de governo (cp_cp1a 30 + cp_cp1b 30)
- [x] S2-CP2 representação e partidos (31)
- [x] S3-CP3 poderes e relações entre poderes (cp_cp3a 25 + cp_cp3b 25)
- [x] S4-CP4a sistemas eleitorais I (25)
- [x] S5-CP4b sistemas eleitorais II (30)
- [x] S6-CP5a teoria do Estado (20)
- [x] S7-CP5b formação dos Estados nacionais (15)
- [x] S8-CP6 formação do Estado brasileiro (20)
- [x] S8-CP7 história do voto e dos partidos (17)
- [x] S9-CP8 política internacional e brasileira contemporânea (30)


### Simulados 3 a 10 (SÓ DEPOIS DO BANCO COMPLETO)
Pedido do usuário (08/12/2026): os simulados devem ser o mais fiéis possível à prova real, em três eixos: (1) relevância, com a distribuição de assuntos pela incidência medida nas provas anteriores, sem assunto que historicamente não cai; (2) nível, com dificuldade igual à da Cebraspe na CD (2025 e 2026), nem mais fácil nem mais "decoreba"; (3) formato, com textos motivadores, comandos que agrupam, extensão dos itens, técnicas de erro e mistura de fontes como em `PADRAO-CD.md`. Antes de cada simulado, compare uma amostra dos itens com os das provas em `dados/referencias-cd/texto/` e ajuste. No bloco de ASR (27 itens por simulado), pelo menos metade dos itens deve tratar do fluxo humano + IA (revisão, alucinação, diarização, normalização, controle de qualidade, fé pública, LGPD), com texto motivador sobre IA em parlamentos; base em `dados/referencias-cd/ASR-CONTEXTO.md`. A técnica pura (espectrograma, end-to-end) fica no nível conceitual.
Decisão do usuário em 08/12/2026: terminar primeiro todos os blocos de questões e só então montar os simulados. Antes de montar, analise as provas anteriores em `dados/referencias-cd/` e meça a incidência de cada assunto (o que a banca mais cobra e como cobra). Distribua os itens de cada simulado por essa incidência, cubra todos os assuntos do edital ao longo dos 8 simulados e varie a peça da discursiva entre eles.

Para ver os assuntos de cada matéria, rode `python3 dados/cd/montar.py`, que mostra n/meta por assunto.

Fila (um item por rodada; publique ao fim de cada simulado):
- [x] SIM-0 medir a incidência por matéria e assunto nas provas de `dados/referencias-cd/texto/` e gravar em `dados/referencias-cd/INCIDENCIA.md` (assuntos que mais caem, forma de cobrança, nível, extensão média dos itens, % de situações hipotéticas); definir a distribuição de assuntos dos 8 simulados e a peça de cada discursiva
- [x] SIM-3 Simulado 3 (P1 + P2 + discursiva)
- [x] SIM-4 Simulado 4
- [x] SIM-5 Simulado 5
- [x] SIM-6 Simulado 6
- [x] SIM-7 Simulado 7
- [x] SIM-8 Simulado 8
- [x] SIM-9 Simulado 9
- [x] SIM-10 Simulado 10


## Registro das rodadas
- 08/12/2026: S8-P10 (74) publicado. Português 114/360.
- 08/12/2026: S7-P9a (37), S6-P6 (26), S3-P3 (22). Português 198/360.
- 08/12/2026: Português completo (360/360). Próximo: Simulado 2.
- 08/12/2026: Simulado 2 pronto (peça: ata sucinta de reunião de comissão). Próximo: PL S2-G1c em diante.
- 08/12/2026: PL S2-G1c (50) e S2-G2 (44). PL 189/900.
- 08/12/2026: PL S9-G1d (46) e S9-G1e (41). PL 276/900. Próximo: S3-G4a (RICD arts. 25–64).
- 08/12/2026: PL S3-G4a (46). PL 322/900. Simulados 3–10 adiados para depois do banco (pedido do usuário).
- 08/12/2026: PL S3-G4b (60) e S3-G4c (46). PL 418/900. Próximo: S4-G6a (RICD 95 em diante).
- 08/12/2026: PL S4-G6a (49) e S5-G6b (47). PL 514/900. Próximo: S5-G6c (RICD 126–140).
- 08/12/2026: PL S5-G6c (45) e S5-G6d (43). PL 602/900. Próximo: S6-G6e (RICD 156–170).
- 08/12/2026: PL S6-G6e (47) e S6-G6f (43). PL 692/900. Próximo: S6-G6g (RICD 186–200).
- 08/12/2026: PL S6-G6g (42), S7-G10a (43) e S7-G10b (42). Fila de PL concluída: 819/900. Próximo: Inglês S1-ING.
- 08/12/2026: Inglês S1-ING (44) e S2-ING (38). ING 82/360. Próximo: S3-ING.
- 08/12/2026: Inglês S3-ING (38) e S4-ING (44). ING 164/360. Próximo: S5-ING.
- 08/12/2026: Inglês S5-ING (38) e S6-ING (38). ING 240/360. Próximo: S7-ING. (Painel: questões respondem com um clique, botão Desfazer, sem campo de comentário.)
- 08/12/2026: Inglês S7, S8 e S9-ING. Inglês completo (360/360). Próximo: ASR.
- 08/12/2026: ASR S4-F1a (49) e S5-F1b (42). ASR 91/250. Filas das demais matérias acrescentadas. Próximo: S7-F2a.
- 08/12/2026: ASR S7-F2a (38) e S8-F2b (35). ASR 164/250. Próximo: S9-F3.
- 08/12/2026: ASR S9-F3 (42): ASR completo (206). LIN S1-L1a (41). Próximo: S1-L1b.
- 08/12/2026: LIN S1-L1b (38) e S2-L2a (39). LIN 118/900. Próximo: S2-L2b.
- 08/12/2026: LIN S2-L2b (41) e S3-L3 (37). LIN 196/900. Próximo: S3-L4.
- 08/12/2026: LIN S3-L4 (38) e S4-L5a (33). LIN 267/900. Próximo: S4-L5b.
- 08/12/2026: LIN S4-L5b (33) e S5-L6a (33). LIN 333/900. Próximo: S5-L6b.
- 08/12/2026: LIN S5-L6b (33) e S6-L7a (34). LIN 400/900. Próximo: S6-L7b.
- 08/12/2026: LIN S6-L7b (30) e S7-L8 (38). LIN 468/900. Próximo: S7-L9a.
- 08/12/2026: LIN S7-L9a (32) e S8-L9b (32). LIN 532/900. Próximo: S8-L10.
- 08/12/2026: LIN S8-L10 (40) e S9-L11a (37). LIN 609/900. Próximo: S9-L11b.
- 08/12/2026: LIN S9-L11b (31): LIN completo (640). ADM S1-A1 (40). Próximo: S1-A2a.
- 08/12/2026: ADM S1-A2a (38) e S2-A2b (34). ADM 112/750. Próximo: S2-A3.
- 08/12/2026: ADM S2-A3 (33) e S3-A4a (42). ADM 187/750. Próximo: S3-A4b.
- 08/12/2026: ADM S3-A4b (37) e S4-A5a (37). ADM 261/750. Próximo: S4-A5b.
- 08/12/2026: ADM S4-A5b (36) e S5-A6 (36). ADM 333/750. Próximo: S5-A7.
- 08/12/2026: ADM S5-A7 (31) e S6-A8 (37). ADM 401/750. Próximo: S6-A9.
- 08/12/2026: ADM S6-A9 (39) e S7-A10 (37). ADM 477/750. Próximo: S7-A11.
- 08/12/2026: ADM S7-A11 (37) e S8-A12 (34). Fila de ADM concluída (548/750). Próximo: TI S1-T4.
- 08/12/2026: TI S1-T4 (36) e S2-T1a (35). TI 71/250. Próximo: S5-T1b.
- 08/12/2026: TI S5-T1b (38) e S8-T2 (35). TI 144/250. Próximo: S8-T3.
- 08/12/2026: TI S8-T3 (34; fila de TI concluída, 178/250) e CON S1-K1 (41). Próximo: S1-K8.
- 08/12/2026: CON S1-K8 (45) e S2-K2a (38). CON 124/450. Próximo: S3-K2b.
- 08/12/2026: CON S3-K2b (31) e S3-K7 (32). CON 187/450. Próximo: S4-K5.
- 08/12/2026: CON S4-K5 (39) e S5-K6a (35). CON 261/450. Próximo: S6-K6b.
- 08/12/2026: CON S6-K6b (34) e S7-K4 (30). Fila de CON concluída (325/450). Próximo: RI S2-G3a.
- 08/12/2026: RI S2-G3a (41) e S2-G3b (42). RI 83/300. Próximo: S4-G5a.
- 08/12/2026: RI S4-G5a (37) e S4-G5b (32). RI 152/300. Próximo: S7-G9.
- 08/12/2026: RI S7-G9 (45) e S8-G10c (38). Fila de RI concluída: 235/300. Próximo: CP S1-CP1.
- 08/12/2026: simulados com modo prova e modo estudo separados (nota e média só do modo prova, botão Deixar em branco). Fila ganhou o reforço por relevância de Português e Inglês antes de CP.
- 08/12/2026: POR reforço de interpretação (por_p10c 36 + por_p10d 34). POR 431/540. Próximo: S2-P2a2 termos da oração.
- 08/12/2026: POR reforço termos (por_p2a2 35) e reescrita I (por_p9a2 35). POR 500/540. Próximo: S6-P6b e S3-P3b.
- 08/12/2026: POR reforço colocação e tempos (por_p6b 20) e pontuação (por_p3b 20). POR 540/540, reforço de Português concluído. Próximo: S4-ING2.
- 08/12/2026: ING reforço (ing_s4b 30, ing_s7b 20, ing_s5b 20). ING 430/430. Reforço por relevância concluído. Próximo: CP S1-CP1.
- 08/12/2026: CP S1-CP1 (60: regimes e democracia; formas e sistemas de governo). CP 60/300. Próximo: S3-CP3 (coalizão e Lijphart, pela incidência), depois S2-CP2.
- 08/12/2026: CP S3-CP3 (50: separação de poderes, Lijphart, presidencialismo de coalizão). CP 110/300. Próximo: S2-CP2.
- 08/12/2026: CP S2-CP2 (31), S4-CP4a (25), S5-CP4b (30). CP 196/300. Próximo: S9-CP8 (política internacional, pela incidência), depois CP5a, CP5b, CP6, CP7.
- 08/12/2026: CP S9-CP8 (30), S6-CP5a (20), S7-CP5b (15). CP 261/300. Próximo: S8-CP6 e S8-CP7.
- 09/12/2026: CP S8-CP6 (20) e S8-CP7 (17). Fila de CP concluída (298/300): banco completo. Correção do "samba" na tela de questões no celular. Próximo: revisão do ASR (transição taquigrafia → registro com IA), depois Simulados 3 a 10.
- 09/12/2026: ASR F4 (44): caso real da Câmara (transição taquígrafo → Registro e Redação, Whisper/Escriba/Azure, WER, vieses, fé pública), pedido do usuário. Pesquisa em `dados/referencias-cd/ASR-CONTEXTO.md`. Próximo: Simulados 3 a 10.
- 09/12/2026: SIM-0 incidência e cotas em `dados/referencias-cd/INCIDENCIA.md`. Simulado 3 pronto (cotas novas; discursivas: vieses do ASR e fé pública, retextualização; peça: debate com aparte + sumário). Próximo: SIM-4.
- 09/12/2026: Simulado 4 pronto (P1 49/90 C, P2 51/90 C; ASR com legenda ao vivo × registro oficial e revisão de alucinação/diarização; discursivas: pronunciamento como gênero oral formal, urgência × prioridade; peça: sumário de sessão deliberativa com várias intervenções). Próximo: SIM-5.
- 09/12/2026: Simulado 5 pronto (P1 51/90 C, P2 51/90 C; ASR com atas automáticas por LLM, CPI com dado sensível e reunião reservada; discursivas: LGPD em transcrições, presidencialismo de coalizão; peça: ata circunstanciada de audiência pública). Próximo: SIM-6.
- 09/12/2026: Simulado 6 pronto (P1 52/90 C, P2 52/90 C; ING com o padrão Hansard de 1907; ASR com controle de qualidade, homófonos e erro de número; discursivas: ethos/pathos/logos, controle de qualidade; peça: revisão de saída do ASR com alucinação e diarização). Próximo: SIM-7.
- 09/12/2026: Simulado 7 pronto (P1 50/90 C, P2 52/90 C; ING sobre dados abertos parlamentares; ASR com identificação de oradores por várias fontes e documento lido; discursivas: discurso direto e indireto, questão de ordem; peça: discurso com citação de colega e carta lida + sumário). Próximo: SIM-8.
- 09/12/2026: Simulado 8 pronto (ASR: viés por grupo de falantes, IA generativa e direitos autorais, sumário por IA; discursiva: IA e autoria, CPI e STF, peça: sumário de quatro pronunciamentos). Próximo: SIM-9.
- 09/12/2026: Simulado 9 pronto (P1 50/90 C, P2 51/90 C; ASR: normalização, transcrição literal × editada, números; discursiva: normalização, partidos políticos; peça: ata de reunião de comissão com votação nominal). Próximo: SIM-10.
- 09/12/2026: Simulado 10 pronto (P1 50/90 C, P2 52/90 C; ASR: legendagem ao vivo e acessibilidade, citações na saída automática; discursiva: intertextualidade, veto; peça: pronunciamento com leitura da CF e verso + sumário). FILA CONCLUÍDA: banco e simulados 1–10 prontos; tarefa agendada desligada.
