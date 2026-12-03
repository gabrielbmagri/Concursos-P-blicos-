"use strict";
const assert = require("assert");
const { gerar, partes } = require("./regras");
const ag = (iso) => partes(new Date(iso));
// 10/11/2026 (terça) 07:10 em Brasília = 10:10 UTC
const base = { hoje: "2026-11-10", prova: "2027-01-17", folgas: ["2026-11-02"], streak: { cur: 5, best: 5, last: "2026-11-09" }, dia: { alvo: 2, feitas: 0, rv: { d: 0, t: 3 }, ak: { d: 0, t: 12 }, q: { d: 0, t: 50 } },
  sem: { n: 3, ini: "2026-11-09", fim: "2026-11-15", total: 10, feitas: 4, qf: 100, qp: 500 }, proximas: ["Poder Legislativo"], revs: [{ n: "Crase", due: "2026-11-08" }, { n: "CF art. 5", due: "2026-11-10" }], estudando: null, metaQ: [{ n: "Crase", f: 20, g: 50 }] };
let r = gerar({ estado: base, cfg: {}, agora: ag("2026-11-10T10:10:00Z"), log: {} });
assert.deepStrictEqual(r.map((x) => x.tipo), ["manha"]);
assert.ok(r[0].email && r[0].titulo.includes("68 dias"));
assert.strictEqual(gerar({ estado: base, cfg: {}, agora: ag("2026-11-10T10:10:00Z"), log: { "manha|2026-11-10": 1 } }).length, 0, "dedupe");
r = gerar({ estado: base, cfg: {}, agora: ag("2026-11-10T23:10:00Z"), log: {} }); // 20:10
assert.ok(r.some((x) => x.tipo === "ofensiva"), "ofensiva em risco");
r = gerar({ estado: { ...base, streak: { cur: 5, best: 5, last: "2026-11-10" } }, cfg: {}, agora: ag("2026-11-10T23:10:00Z"), log: {} });
assert.ok(!r.some((x) => x.tipo === "ofensiva"), "já estudou hoje");
r = gerar({ estado: { ...base, streak: { cur: 5, best: 5, last: "2026-11-07" } }, cfg: {}, agora: ag("2026-11-10T23:10:00Z"), log: {} });
assert.ok(!r.some((x) => x.tipo === "ofensiva"), "ofensiva já perdida (gap 3)");
r = gerar({ estado: base, cfg: { pausaAte: "2026-11-11" }, agora: ag("2026-11-10T10:10:00Z"), log: {} });
assert.strictEqual(r.length, 0, "pausa dos lembretes");
assert.ok(gerar({ estado: base, cfg: { pausaAte: "2026-11-10" }, agora: ag("2026-11-10T10:10:00Z"), log: {} }).length > 0, "pausa termina no dia");
r = gerar({ estado: base, cfg: { regras: { manha: false } }, agora: ag("2026-11-10T10:10:00Z"), log: {} });
assert.strictEqual(r.length, 0, "regra desligada");
r = gerar({ estado: base, cfg: {}, agora: ag("2026-11-10T17:20:00Z"), log: {} }); // 14:20
assert.ok(r.some((x) => x.tipo === "duro"), "cutucada dura");
r = gerar({ estado: base, cfg: {}, agora: ag("2026-11-10T20:30:00Z"), log: {} }); // 17:30
assert.ok(r.some((x) => x.tipo === "revisoes"));
r = gerar({ estado: base, cfg: {}, agora: ag("2026-11-10T00:30:00Z"), log: {} }); // 21:30 do dia 9
assert.ok(!r.some((x) => x.tipo === "meta_dia"), "snapshot de outro dia não dispara meta_dia");
r = gerar({ estado: base, cfg: {}, agora: ag("2026-11-11T00:30:00Z"), log: {} }); // 21:30 dia 10
assert.ok(r.some((x) => x.tipo === "meta_dia"));
r = gerar({ estado: { ...base, hoje: "2026-11-14", streak: { cur: 5, best: 5, last: "2026-11-14" } }, cfg: {}, agora: ag("2026-11-14T21:10:00Z"), log: {} }); // sábado 18:10
assert.ok(r.some((x) => x.tipo === "semana" && x.key.startsWith("semana|sab")));
r = gerar({ estado: { ...base, hoje: "2026-11-15" }, cfg: {}, agora: ag("2026-11-15T21:10:00Z"), log: {} }); // domingo
assert.ok(r.some((x) => x.tipo === "semana" && x.email));
r = gerar({ estado: { ...base, hoje: "2026-12-18" }, cfg: {}, agora: ag("2026-12-18T11:10:00Z"), log: {} }); // 08:10, 30 dias
assert.ok(r.some((x) => x.tipo === "prazos" && x.titulo.includes("30")));
r = gerar({ estado: { ...base, estudando: { n: "Crase", desde: Date.parse("2026-11-10T10:00:00Z") } }, cfg: {}, agora: ag("2026-11-10T16:00:00Z"), log: {} }); // 6h depois
assert.ok(r.some((x) => x.tipo === "demora"));
r = gerar({ estado: base, cfg: {}, agora: ag("2026-11-10T13:30:00Z"), log: {} }); // 10:30, atrasado mas ainda dentro da janela longa
assert.ok(r.some((x) => x.tipo === "manha"), "resumo do dia ainda sai às 10:30");
const { gerarDieta } = require("./dieta");
// Dieta: terça 11:50 em Brasília = 14:50 UTC; o aviso do almoço (12:00) sai às 11:45
let dd = gerarDieta({ dieta: { days: {} }, cfg: {}, agora: ag("2026-11-10T14:50:00Z"), log: {} });
assert.deepStrictEqual(dd.map((x) => x.tipo), ["dieta-m3"]);
assert.ok(dd[0].titulo.includes("Almoço no trabalho") && dd[0].corpo.includes("120 g peito de frango"));
assert.strictEqual(gerarDieta({ dieta: { days: { "2026-11-10": { m3: 1 } } }, cfg: {}, agora: ag("2026-11-10T14:50:00Z"), log: {} }).length, 0, "refeição já marcada");
assert.strictEqual(gerarDieta({ dieta: { days: {} }, cfg: {}, agora: ag("2026-11-10T14:50:00Z"), log: { "dieta|2026-11-10|m3": 1 } }).length, 0, "dedupe");
assert.strictEqual(gerarDieta({ dieta: { days: {} }, cfg: { regras: { dieta: false } }, agora: ag("2026-11-10T14:50:00Z"), log: {} }).length, 0, "regra desligada");
assert.strictEqual(gerarDieta({ dieta: { days: {} }, cfg: { pausaAte: "2026-12-01" }, agora: ag("2026-11-10T14:50:00Z"), log: {} }).length, 0, "a pausa também cala a dieta");
assert.strictEqual(gerarDieta({ dieta: { days: {} }, cfg: { pausaAte: "2026-11-10" }, agora: ag("2026-11-10T14:50:00Z"), log: {} }).length, 1, "a dieta volta no dia marcado");
assert.strictEqual(gerarDieta({ dieta: { days: {} }, cfg: { desligado: true }, agora: ag("2026-11-10T14:50:00Z"), log: {} }).length, 0, "botão geral desligado cala a dieta");
assert.strictEqual(gerar({ estado: base, cfg: { desligado: true }, agora: ag("2026-11-10T10:10:00Z"), log: {} }).length, 0, "botão geral desligado cala os estudos");
assert.strictEqual(gerarDieta({ dieta: { days: {} }, cfg: {}, agora: ag("2026-11-15T14:50:00Z"), log: {} }).length, 0, "domingo livre");
assert.deepStrictEqual(gerarDieta({ dieta: { days: {} }, cfg: {}, agora: ag("2026-12-06T12:10:00Z"), log: {} }).map((x) => x.tipo), ["dieta-pesagem"], "domingo 9h: pesagem");
assert.strictEqual(gerarDieta({ dieta: { days: {}, med: { "2026-12-06": { p: 82, t: 1 } } }, cfg: {}, agora: ag("2026-12-06T12:10:00Z"), log: {} }).length, 0, "pesagem já registrada");
assert.strictEqual(gerarDieta({ dieta: { days: {} }, cfg: {}, agora: ag("2026-12-06T12:10:00Z"), log: { "pesagem|2026-12-06": 1 } }).length, 0, "pesagem: dedupe");
assert.strictEqual(gerarDieta({ dieta: { days: {} }, cfg: { pausaAte: "2026-12-07" }, agora: ag("2026-12-06T12:10:00Z"), log: {} }).length, 0, "pausa cala a pesagem");
assert.deepStrictEqual(gerarDieta({ dieta: { days: {} }, cfg: {}, agora: ag("2026-12-05T10:45:00Z"), log: {} }).map((x) => x.tipo), ["dieta-pesagem", "dieta-s1"], "sábado 07:45: pesagem e café");
assert.deepStrictEqual(gerarDieta({ dieta: { days: {}, med: { "2026-12-05": { p: 82, t: 1 } } }, cfg: {}, agora: ag("2026-12-05T10:45:00Z"), log: {} }).map((x) => x.tipo), ["dieta-s1"], "sábado: peso já registrado");
assert.strictEqual(gerarDieta({ dieta: { days: {} }, cfg: {}, agora: ag("2026-11-10T16:00:00Z"), log: {} }).length, 0, "13:00 fora da janela");
/* sábado tem plano próprio: 12:50 em Brasília avisa o almoço das 13:00 (s3); às 11:20 avisa o pós-treino (s2) */
assert.deepStrictEqual(gerarDieta({ dieta: { days: {} }, cfg: {}, agora: ag("2026-11-28T15:50:00Z"), log: {} }).map((x) => x.tipo), ["dieta-s3"], "sábado: almoço das 13:00");
assert.deepStrictEqual(gerarDieta({ dieta: { days: {} }, cfg: {}, agora: ag("2026-11-28T14:20:00Z"), log: {} }).map((x) => x.tipo), ["dieta-s2"], "sábado: pós-treino");
assert.strictEqual(gerarDieta({ dieta: { days: { "2026-11-28": { s3: 1 } } }, cfg: {}, agora: ag("2026-11-28T15:50:00Z"), log: {} }).length, 0, "sábado: almoço já marcado");
console.log("ok: regras dos lembretes");
