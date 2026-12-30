# Contexto do projeto: Painel de Metas

Repositório dos painéis de estudo. Fale sempre em português, de forma direta e curta.

## O que existe

- **Painel da Câmara dos Deputados** (principal): `painel/template.html` + `dados/cronograma.json` → `python3 painel/build.py` gera `painel/index.html`. Abas de metas, revisões, questões, Ankis, desempenho, jornada, lembretes e biblioteca. Detalhes em `painel/LEIA-ME.md`.
- **Inglês** (aba do menu e meta semanal ING): cada meta S1/S2/S3-ING abre uma missão gamificada com kit de prova, vocabulário no Anki, 2 textos e o desafio (itens C/E respondidos na própria tela). Conteúdo em `dados/ingles_conteudo.py` (gera `dados/ingles.json`; o build embute). Itens e cartões entram sozinhos no banco do usuário ao abrir a missão (matéria ING, `mid` = id da meta). Nova missão: acrescente em `MISSOES` com o id da meta.
- **Banco de questões e simulados da Câmara** (`painel/cd/`, endereço próprio painel-de-metas.web.app/cd, app "CD"; também no menu do Atlas; /questoes/ redireciona): treino por matéria e assunto (só C/E, correção na hora), bloco geral, simulados completos no formato do edital (P1 + P2 em 5 h, discursiva com 2 questões e peça técnica, impressão no layout do caderno). Fontes em `dados/cd/`, montagem com `python3 dados/cd/montar.py`. Detalhes em `dados/cd/LEIA-ME.md`. Situação (09/12/2026): banco completo e os 10 simulados prontos (3 a 10 calibrados pela incidência em `dados/referencias-cd/INCIDENCIA.md`); fila em `dados/cd/ROTEIRO.md` concluída e tarefa agendada desligada.
- **GCM Angra dos Reis** (`painel/gcm/`, sistema novo e independente, não usa código do Atlas nem da CPA): edital verticalizado na tela inicial e questões por tópico. Questões em `dados/gcm/questoes/<tópico>*.txt` (formato no topo de `dados/gcm/montar.py`), tópicos em `dados/gcm/edital.json`; `python3 dados/gcm/montar.py` valida e gera `painel/gcm/q/`. Site próprio: gcm-angra.web.app (Hosting separado, `firebase.gcm.json`), com login da mesma conta do Atlas e progresso em `usuarios/{uid}/gcm`; no ar desde 28/12/2026. Publicar só ele: o comando de deploy abaixo com `--config firebase.gcm.json` (não toca nos outros sites). O deploy carimba a versão sozinho (`dados/gcm/carimbar.py`), e o app instalado mostra "Nova versão disponível". Tela inicial sem título e ícone só na cor pérola, a pedido do usuário. Há também um fluxo no GitHub Actions (`.github/workflows/gcm-angra.yml`) que publica a cada push em `painel/gcm/` se o segredo `FIREBASE_SERVICE_ACCOUNT` for cadastrado (em 28/12 não estava). O artifact privado do usuário continua valendo (sincroniza pelo `db`). Matérias na ordem do edital oficial, começando por Português. A CF vale com emendas publicadas até 18/11/2026 (a EC 142/2026 fica fora). Situação em 28/12/2026: 50 tópicos, 5.185 questões (100 ou mais em cada; Português 201, Trânsito 150). Não mude enunciado que já está no ar: o id vem dele e o progresso se perde (alternativas e comentários podem mudar, sem trocar a ordem). O aviso "certa longa" do `montar.py` deve ficar zerado. Gabarito de professor (pedido do usuário em 30/12): `dados/gcm/gabaritos/<tópico>.txt`, linha `id|explicação|erro da 1ª errada;;erro da 2ª;;erro da 3ª;;erro da 4ª`, na ordem do arquivo de questões e sem citar letras. `python3 dados/gcm/lote.py <tópico>` lista as que faltam e `lote.py <tópico> curtos` acusa as telegráficas. Explicação curta, em linguagem fácil, com exemplo ou macete; cada erro diz o motivo, nunca só "Não." nem só o artigo. Matérias da tela inicial vêm fechadas (um toque abre, outro fecha). Vade Mecum por lei (40 normas): `dados/gcm/vade.py`, textos em `dados/gcm/leis/`, saída em `painel/gcm/v/`.
- **Painel da CPA (Anbima)**: DESATIVADO em 03/12/2026 (usuário aprovado). O código saiu do site e foi guardado em `arquivo/cpa-painel/`; os dados dele continuam no Firestore (`usuarios/{id}/cpa` e `cpa_simulados`). Para reativar, mova a pasta de volta para `painel/cpa/` e publique.
- **Lembretes** (push e e-mail): `functions/`, ver `functions/LEMBRETES.md`. A pausa fica em `pausaAte` e o botão geral em `desligado: true` (Firestore `notif/config`); os dois calam todos os avisos, inclusive os da dieta.

## Publicar

**Antes de publicar:** rode `git fetch --all` e confira se algum branch `claude/*` tem commits que o seu não tem (`git log HEAD..origin/<branch>`). Várias sessões publicam o mesmo site; o deploy sobe a pasta `painel/` inteira e apaga o que outra sessão publicou. Junte (`git merge`) antes de publicar e mande o resultado para `main`.

**Dieta: contas conferidas.** `python3 painel/build.py` roda `node testes/dieta.js` e para se alguma conta da dieta falhar (metas de 2.400 kcal, trocas, ajuste automático, refeição trocada ou marcada que não pode mudar, dias passados gravados em `testes/dieta-historico.json`). Nunca publique com falha. Mudou o plano de propósito? Ajuste as faixas/bases no teste; mudança em dia passado é erro.

Dieta e Academia (`painel/dieta/`, `painel/academia/`) mostram "Nova versão disponível" quando a versão no ar muda: rode `python3 painel/carimbar.py` (o `build.py` já chama) antes de publicar, senão o aviso não aparece.

Hosting no projeto Firebase `educacional-511014`, sites `painel-de-metas` e `educacional-511014`, pasta pública `painel`. A conta de serviço é enviada pelo usuário na conversa (nunca grave a chave no repositório nem a mostre):

```
GOOGLE_APPLICATION_CREDENTIALS=<caminho do JSON enviado> npx -y firebase-tools@13 deploy --only hosting --project educacional-511014 --non-interactive
rm -f firebase-debug.log painel/firebase-debug.log
```

## Reorganizar as metas (Câmara)

Edite `dados/plano.json` (`inicio`, `dias_sem_estudo`, `sem_fechamento`, `metas_por_semana` = 15) e rode `python3 dados/reorganizar.py` (simulação) e depois `--aplicar`; em seguida build e deploy. Detalhes em `dados/REORGANIZAR.md`.

Preferências do usuário quando ele volta de uma pausa:
- Nunca jogar tudo o que está pendente num único dia. Diluir revisões atrasadas ao longo da semana (no máximo 2 atrasadas por dia), incluindo caderno de erros, e ajustar as metas a partir do dia da volta.
- Desligar os lembretes durante a pausa (`pausaAte` = dia da volta).

## Situação atual (07/12/2026)

- Câmara: voltou em 07/12/2026. Português e Inglês contam como meta: por semana, 1 de Inglês e 2 de Português dentro do total (`reserva_por_semana` no plano). Nas semanas S13 e S14 o Inglês sai e entram Processo legislativo II e III. Semana de 07/12: 2 metas por dia de segunda a sábado (12 na semana), revisão geral no sábado, simulado no domingo, sem revisões. A partir de 14/12: 3 metas por dia de segunda a sábado (18 na semana). Revisões: a primeira em 72h (não 24h), nenhuma antes de 14/12 e no máximo 3 por dia de segunda a sábado; dia cheio empurra para o próximo com vaga (lógica `capRev` no template; parâmetros em `meta.revisoes` e `meta.ritmo_diario` do cronograma). A partir de 06/01/2027, até 6 revisões por dia. O caderno de erros da semana é feito na revisão geral de sábado (plano: `sem_caderno_domingo`).
- CPA: aprovado em 03/12/2026; painel desativado.

## Questões, Ankis e simulados

- **"Monte X com base nas nossas referências da CD"** (e qualquer pedido de questões inéditas, simulado, Anki ou discursiva da Câmara): a referência PRINCIPAL são as provas anteriores da Câmara e o simulado do cargo, em `dados/referencias-cd/`. Leia antes `dados/referencias-cd/PADRAO-CD.md` (formato, estilo, técnicas de erro e receitas) e consulte os textos em `dados/referencias-cd/texto/`. O simulado do Estratégia não vai para o git (direito autoral, repositório público): fica só na Biblioteca do usuário.

- Itens do Portal de Questões ANBIMA (marcados como confidenciais) nunca vão para `painel/` nem para o git: o usuário os anexa pelo painel e eles ficam só na conta dele. Use-os como referência de estilo e de temas para escrever questões próprias.

- Método de questões e de Ankis: `painel/FORMATO-QUESTOES.md` e `painel/FORMATO-BARALHOS.md` (progressão pedagógica, fidelidade à banca, gabarito comentado que ensina, sem estatísticas inventadas).
- Simulados da CPA: regras de 2026 (JCP 17,5%, FGC R$ 250 mil por conglomerado e R$ 1 milhão a cada 4 anos, Lei 14.754/2023, Lei 14.803/2024 etc.). A certa não pode ser visivelmente mais longa que os distratores, e não se repetem enunciados entre simulados.
