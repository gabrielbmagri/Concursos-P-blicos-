"use strict";
/* Avisos das refeições. Lê o que a página /dieta/ grava em usuarios/<id>/dieta/log
   ({ since, days: { "AAAA-MM-DD": { m1: timestamp, ... } }, tr: trocas, ex: extras }) e avisa antes de cada refeição ainda não marcada.
   O plano abaixo espelha o de painel/dieta/index.html: se mudar lá, mude aqui. */
const PLANO = [
  { id: "m1", h: "05:30", n: "Saída de casa", f: "100 g banana amassada, 15 g leite em pó, 10 g mel, 15 g granola" },
  { id: "m2", h: "07:30", n: "Café no trabalho", f: "Crepioca (2 ovos, 40 g goma, 30 g queijo), café preto" },
  { id: "m3", h: "12:00", n: "Almoço no trabalho", f: "140 g macarrão cozido, 120 g peito de frango grelhado (ou a troca escolhida)" },
  { id: "m4", h: "14:30", n: "Almoço em casa", f: "140 g macarrão cozido, 120 g peito de frango grelhado, alface, tomate, 5 ml azeite" },
  { id: "m5", h: "17:45", n: "Pré-treino", f: "3 ovos fritos (ou 75 g frango grelhado, se trocou), 2 fatias de pão, 30 g ricota light, banana 100 g, 10 g mel" },
  { id: "m6", h: "21:00", n: "Janta", f: "140 g macarrão cozido, 120 g peito de frango grelhado, 5 ml azeite" }
];
/* Sábado: acorda por volta das 8h, academia por volta das 10h, um almoço só. */
const PLANO_SABADO = [
  { id: "s1", h: "08:00", n: "Café da manhã", f: "Crepioca (2 ovos, 40 g goma, 30 g queijo), banana 100 g, 15 g mel, café preto" },
  { id: "s2", h: "11:30", n: "Pós-treino", f: "Vitamina: 300 ml leite desnatado, banana 100 g, 20 g leite em pó, 10 g mel" },
  { id: "s3", h: "13:00", n: "Almoço", f: "195 g macarrão cozido, 150 g peito de frango grelhado, salada, 10 ml azeite" },
  { id: "s4", h: "16:30", n: "Lanche da tarde", f: "3 ovos fritos (ou 75 g frango grelhado, se trocou), 2 fatias de pão, 30 g ricota light, banana 100 g, 10 g mel" },
  { id: "s5", h: "20:00", n: "Janta", f: "150 g macarrão cozido, 125 g peito de frango grelhado, 5 ml azeite" }
];
/* dias atípicos: espelham ATIPICOS de painel/dieta/index.html */
const ATIPICOS = {
  "2026-12-03": [
    PLANO[0],
    { id: "a2", h: "07:30", n: "Café no trabalho", f: "120 g batata cozida, 70 g linguiça assada, 2 ovos cozidos, café preto" },
    PLANO[2],
    { id: "a4", h: "17:00", n: "Lanche no trabalho", f: "Crepioca doce: 3 ovos, 40 g goma, 15 g leite em pó, 100 g banana, 15 g granola, canela" },
    { id: "a5", h: "20:30", n: "Janta", f: "140 g macarrão cozido, 150 g peito de frango grelhado, 5 ml azeite" },
  ],
};
const ANTECEDENCIA = 15; // minutos antes da refeição
const PESAGEM_H = "09:00"; // domingo: peso e cintura
const PESAGEM_SAB_H = "07:40"; // sábado: só o peso, em jejum, antes do café das 08:00
const JANELA_DIETA = 60; // minutos em que o aviso ainda pode sair depois de ficar devido
const minDe = (hhmm) => { const [h, m] = hhmm.split(":").map(Number); return h * 60 + m; };

/* Domingo não tem aviso de refeição, só o da pesagem. Aviso sai uma vez por refeição e só se ela ainda não foi marcada. */
function gerarDieta({ dieta, cfg, agora, log }) {
  const out = [];
  cfg = cfg || {};
  if (cfg.desligado === true) return out; // botão geral desligado
  if (cfg.pausaAte && agora.data < cfg.pausaAte) return out; // a pausa vale para todos os avisos, inclusive os da dieta
  if ((cfg.regras || {}).dieta === false) return out;
  if (agora.dow === 0) {
    /* domingo: sem aviso de refeição; só lembra a pesagem da semana às 9h se ainda não foi registrada */
    const med = dieta && dieta.med && dieta.med[agora.data];
    const quando = minDe(PESAGEM_H);
    if (med && !med.del) return out;
    if (agora.min < quando || agora.min >= quando + JANELA_DIETA) return out;
    const key = `pesagem|${agora.data}`;
    if (log && (log[key] || log[key.replace(/[.\/]/g, "_")])) return out;
    out.push({ tipo: "dieta-pesagem", key, titulo: "Pesagem da semana", corpo: "Em jejum: peso e cintura na altura do umbigo. Anote no painel da Dieta.", email: null, link: "https://painel-de-metas.web.app/dieta/" });
    return out;
  }
  if (agora.dow === 6) {
    const med = dieta && dieta.med && dieta.med[agora.data];
    const quando = minDe(PESAGEM_SAB_H);
    const key = `pesagem|${agora.data}`;
    if (!(med && !med.del && med.p) && agora.min >= quando && agora.min < quando + JANELA_DIETA && !(log && (log[key] || log[key.replace(/[.\/]/g, "_")])))
      out.push({ tipo: "dieta-pesagem", key, titulo: "Pesagem de sábado", corpo: "Em jejum, antes do café: só o peso. Anote no painel da Dieta.", email: null, link: "https://painel-de-metas.web.app/dieta/" });
  }
  const feitas = (dieta && dieta.days && dieta.days[agora.data]) || {};
  const plano = ATIPICOS[agora.data] || (agora.dow === 6 ? PLANO_SABADO : PLANO);
  for (const m of plano) {
    const quando = minDe(m.h) - ANTECEDENCIA;
    if (agora.min < quando || agora.min >= quando + JANELA_DIETA) continue;
    if (feitas[m.id]) continue;
    const key = `dieta|${agora.data}|${m.id}`;
    if (log && log[key.replace(/[.\/]/g, "_")]) continue;
    if (log && log[key]) continue;
    out.push({ tipo: `dieta-${m.id}`, key, titulo: `Daqui a ${ANTECEDENCIA} min: ${m.n} (${m.h})`, corpo: m.f, email: null, link: "https://painel-de-metas.web.app/dieta/" });
  }
  return out;
}

module.exports = { gerarDieta, PLANO, PLANO_SABADO };
