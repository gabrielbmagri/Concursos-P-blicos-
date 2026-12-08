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
- [x] Simulado 2: P1 + P2, 90 + 90 itens, e a discursiva, com uma peça diferente da do Simulado 1. Faça depois de Português.

### Processo legislativo (cerca de 50 por assunto)
- [x] S1-G1a (46)
- [x] S1-G1b (49)
- [x] S2-G1c
- [x] S2-G2
- [x] S9-G1d
- [x] S9-G1e
- [ ] S3-G4a
- [ ] S3-G4b
- [ ] S3-G4c
- [ ] S4-G6a
- [ ] S5-G6b
- [ ] S5-G6c
- [ ] S5-G6d
- [ ] S6-G6e
- [ ] S6-G6f
- [ ] S6-G6g
- [ ] S7-G10a
- [ ] S7-G10b

### Inglês (meta 360)
Textos em inglês. S1/S4/S7-ING têm 44 itens cada; os demais têm 38.
- [ ] S1-ING
- [ ] S2-ING
- [ ] S3-ING
- [ ] S4-ING
- [ ] S5-ING
- [ ] S6-ING
- [ ] S7-ING
- [ ] S8-ING
- [ ] S9-ING

### Simulado 3

### Linguagem (LIN, cerca de 50 por assunto)

### Administração (ADM)

### Simulado 4

### Constituição (CON)

### Regimento interno (RI)

### Simulado 5

### Assessoramento (ASR)

### TI

### Controle e processo (CP)

### Simulados 6 a 10
Intercale os simulados 6 a 10 com o que faltar do banco.

Para ver os assuntos de cada matéria, rode `python3 dados/cd/montar.py`, que mostra n/meta por assunto.

## Registro das rodadas
- 08/12/2026: S8-P10 (74) publicado. Português 114/360.
- 08/12/2026: S7-P9a (37), S6-P6 (26), S3-P3 (22). Português 198/360.
- 08/12/2026: Português completo (360/360). Próximo: Simulado 2.
- 08/12/2026: Simulado 2 pronto (peça: ata sucinta de reunião de comissão). Próximo: PL S2-G1c em diante.
- 08/12/2026: PL S2-G1c (50) e S2-G2 (44). PL 189/900.
- 08/12/2026: PL S9-G1d (46) e S9-G1e (41). PL 276/900. Próximo: S3-G4a (RICD arts. 25–64).
