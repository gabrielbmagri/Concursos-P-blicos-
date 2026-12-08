# Banco de questões e simulados da Câmara (painel/questoes/)

Sistema à parte, em `painel-de-metas.web.app/questoes/` (menu do Atlas: "Banco de questões e simulados"). Mesmo login do painel; o progresso fica em `usuarios/{uid}/cd/estado`. As questões C/E do banco do Atlas (`usuarios/{uid}/questoes`) aparecem junto, sem duplicar (só leitura).

Tela: página única no visual do CPA (verde Câmara): contagem, cartões por matéria (P1 e P2), blocos gerais, desempenho, erradas e simulados. O treino abre direto numa tela de prova com filtros embutidos (assuntos, quais questões, origem, ordem), ir para o assunto, próximo assunto, 1ª, aleatória, ocultar feitas e mapa.

## Fontes
- `simulados/sNN_p1.py` (itens 1–90), `sNN_p2.py` (91–180) e `sNN_disc.py` (2 questões + peça técnica, com aspectos e padrão de resposta).
- `banco/*.py`: banco de treino por matéria (mesmo formato: `TEXTOS` e `GRUPOS`).
- Item: `(meta_id, "C"/"E", enunciado, comentário, para lembrar)`. O assunto é o id da meta do cronograma; a matéria do grupo (`POR ING ADM CON RI TI` na P1, `LIN ASR PL CP` na P2) precisa bater com a meta.

## Regras do simulado (edital)
Distribuição fixa: POR 22, ING 10, ADM 18, CON 13, RI 12, TI 15 | LIN 23, ASR 27, PL 30, CP 10. Certos entre 40% e 60% em cada prova. Discursiva: questões de 15 pontos (aspectos somam 15) e peça de 30 pontos. Enunciados não se repetem entre simulados e banco.

## Montar
`python3 dados/cd/montar.py` valida tudo e grava `painel/questoes/dados/` (index.json, banco.json, sNN.json). Depois publique (ver CLAUDE.md).

## Próximos passos
Banco: meta de 50 itens novos por assunto; Português e Inglês têm 360 cada (60 por semana × 6 semanas até a prova), repartidos pela incidência nas provas Cebraspe da CD (tabela `META_BANCO` em `montar.py`, que imprime o progresso). Feito: PL S1-G1a e S1-G1b. Depois: resto de PL, Português, Inglês e as demais matérias, com os simulados 2 a 10 intercalados.
