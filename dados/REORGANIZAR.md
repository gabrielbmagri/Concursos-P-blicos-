# Como reorganizar as metas por semana

O plano é refeito do zero a cada vez, a partir de três arquivos. Por isso subir ou descer o ritmo (10, 15, 20 metas por semana) não embaralha nada.

- `dados/cronograma.json`: as metas. Cada uma guarda `seq`, a posição na ordem original do plano, e `semana_plano`, a semana em que ela nasceu.
- `dados/estado.json`: o que já foi concluído e o que já tem registro no painel (ids das metas). Precisa ser atualizado antes de reorganizar.
- `dados/plano.json`: os parâmetros.
  - `metas_por_semana`: ritmo semanal (conta de segunda a sábado; o caderno de erros de domingo fica fora).
  - `inicio`: a data a partir da qual se reorganiza. Semanas anteriores ficam só com o que foi concluído.
  - `dias_sem_estudo`: datas de folga. O teto da semana cai na proporção (5 dias de 6 = 5/6 do ritmo).
  - `ajustes_por_semana`: ritmo próprio de uma semana, por exemplo `{"S8": {"metas": 6}}`.
  - `cortar_excedente`: se `true`, o que não couber no ritmo escolhido fica fora do plano (escondido e guardado) e volta sozinho quando o ritmo sobe.
  - `fora_do_plano`: ids de metas que você decidiu deixar de fora de vez. Ficam guardadas e escondidas até ganharem registro.
  - `semanas_fixas`: semanas que nunca mudam (a da prova, S15).

Regras: a ordem original das metas nunca muda; o que ainda não foi feito é redistribuído nessa ordem, semana por semana, até o teto. Cadernos de erros de domingo e revisões gerais só existem em semanas que têm estudo. Se as metas não couberem até a semana 14 e `cortar_excedente` estiver desligado, o script avisa e não grava nada.

Passos: atualizar `estado.json` (ver o painel), editar `plano.json`, rodar `python3 dados/reorganizar.py` para simular e `python3 dados/reorganizar.py --aplicar` para gravar, depois `python3 painel/build.py` e publicar.

Ritmo por primeira passada (a partir de 28/10/2026): `contar_apenas: ["teoria_questoes"]` faz só as metas de primeira passada contarem no teto (`metas_por_semana`: 18 = 3 por dia). Blocos de questões, inglês etc. acompanham na ordem do plano, no máximo `outros_por_semana` (10) por semana, e nunca passam à frente da primeira passada.

Distribuição dentro da semana (vale em toda reorganização): as metas pendentes de cada semana são intercaladas para que a mesma matéria nunca fique em seguida e cada matéria fique espalhada de forma proporcional; a ordem das metas de uma mesma matéria entre si (a do plano) nunca muda. `limite_por_semana` (ex.: `{"POR": 2}`) limita quantas metas visíveis de uma matéria entram na semana; o que passar vai para a semana seguinte.

`sem_fechamento` (ex.: `["S5"]`): semanas que ficam sem caderno de erros de domingo e sem revisão semanal, por terem só um dia de estudo (por exemplo, depois de uma pausa). A semana seguinte volta a ter os dois.

Volta de 07/12/2026: `dias_uteis` = 6 (segunda a sábado), `metas_por_semana` = 18 (3 por dia) e `ajustes_por_semana` S10 = 12 (2 por dia). O ritmo diário do painel fica em `meta.ritmo_diario` do cronograma, e o teto de revisões em `meta.revisoes` (`primeira_dias`, `max_por_dia`, `retomada`, `dias_semana`).

Vagas fixas por semana (desde 07/12/2026): `reserva_por_semana` (ex.: `{"ING": 1, "POR": 2}`) faz TODAS as metas contarem no teto (`metas_por_semana` e `ajustes_por_semana`), com vagas garantidas para essas matérias, que também não passam disso. O resto do teto vai para as demais metas, na ordem do plano. Substitui `contar_apenas`, `outros_por_semana` e `limite_por_semana`. No painel, `"todas": true` em `meta.ritmo_diario` faz Português e Inglês contarem na meta do dia.

Trocas pontuais: `ajustes_por_semana` aceita `reserva` por semana (ex.: `"S13": {"metas": 18, "reserva": {"ING": 0, "POR": 2}}`), e `antes_de` (`{"id": "id_alvo"}`) põe uma meta na fila logo antes de outra. Em 07/12/2026: sem Inglês em S13 e S14, e Processo legislativo II e III (S9-G1d, S9-G1e) entram no lugar.
