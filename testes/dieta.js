#!/usr/bin/env node
/* Verificação automática das contas da dieta (painel/dieta/index.html).
   Rode antes de publicar:  node testes/dieta.js
   O build (painel/build.py) roda este teste e para se alguma regra falhar.
   Regras conferidas:
    1. alimentos: calorias batem com 4·P + 4·C + 9·G (pega erro de digitação na tabela)
    2. bases das refeições: os números digitados batem com os alimentos listados (conta refeita à parte)
    3. metas do dia: dia de semana, sábado e domingo perto de 2.400 kcal, proteína na faixa
    4. sem trocas: o previsto do dia é igual à meta
    5. cada refeição: kcal/macros do painel = soma refeita aqui, alimento por alimento
    6. trocas (uma e duas de cada vez, e os pratos de domingo): kcal e proteína fecham;
       se não fecharem, o painel tem de estar avisando
    7. pão do lanche, doces e complementos nunca mudam; trocadas se ajustam mas mantêm o alimento escolhido
    8. refeição marcada ou travada ("Já preparei") não muda depois (novas trocas, extras)
   13. flexibilidade: trocando todas as refeições principais, o dia ainda fecha
   14. toda troca que o painel OFERECE (botão visível) deixa o dia fechado — uma e duas seguidas, com e sem refeições marcadas
    9. marcar tudo dá o mesmo total que o previsto
   10. quantidades plausíveis (nada abaixo de 40% do plano nas que se ajustam, nada gigante)
   11. salvar e recarregar (norm) mantém as escolhas
   12. dias passados: metas iguais às gravadas em testes/dieta-historico.json (mudança no plano não pode alterar o passado) */
const fs=require('fs'),path=require('path'),http=require('http');
const {chromium}=require('playwright');
const ROOT=path.resolve(__dirname,'..'),PAINEL=path.join(ROOT,'painel'),HIST=path.join(__dirname,'dieta-historico.json');
const ANCORA="setView('hoje');\ninitDb();";
const EXPOE="window.__D={oferecida:oferecida,travar:travar,travada:travada,trocou:trocou,ajuste:ajuste,previsto:previsto,targetFor:targetFor,planFor:planFor,getState:function(){return state},setState:function(x){state=x;AJ_CACHE={}},setTroca:setTroca,setMeal:setMeal,mealMac:mealMac,qtyOf:qtyOf,escolha:escolha,opts:opts,slotsDe:slotsDe,baseDe:baseDe,semAzDe:semAzDe,FOODS:FOODS,dayStats:dayStats,feito:feito,norm:norm,exMac:exMac};\n";

function servidor(){return new Promise(res=>{const s=http.createServer((rq,rs)=>{let f=path.join(PAINEL,decodeURIComponent(rq.url.split('?')[0]));
  if(!f.startsWith(PAINEL)){rs.writeHead(403);return rs.end()}if(fs.existsSync(f)&&fs.statSync(f).isDirectory())f=path.join(f,'index.html');
  if(!fs.existsSync(f)){rs.writeHead(404);return rs.end()}let b=fs.readFileSync(f);
  if(f===path.join(PAINEL,'dieta','index.html')){const t=b.toString();if(!t.includes(ANCORA)){rs.writeHead(500);return rs.end('ancora')}b=Buffer.from(t.replace(ANCORA,EXPOE+ANCORA))}
  rs.writeHead(200,{'Content-Type':f.endsWith('.html')?'text/html; charset=utf-8':f.endsWith('.js')?'text/javascript':'application/octet-stream'});rs.end(b)});
  s.listen(0,'127.0.0.1',()=>res(s))})}

/* bases conferidas à parte: [alimento, gramas] de cada refeição (a partir de 15/12/2026) */
const BASES={
 m1:[['banana',100],['leitepo',15],['granola',15]],
 m2:[],m3:null,m4:null,
 m5:[['banana',100]],
 m6:[['azeite',5*0.92]],
 s1:[['banana',100]],
 s2:[['leite',300],['banana',100],['leitepo',20]],
 s3:null,s4:[['banana',100]],s5:[['azeite',5*0.92]],
 d6:[['banana',100],['leite',200]],d8:null,
 /* semana de secar (28 a 31/12/2026) */
 c2:[],c3:null,c4:null,c5:[['banana',100]],c6:[['azeite',5*0.92]],c3x:null,c4x:null,c5x:[['banana',100]],c6x:null,c7:[['azeite',10*0.92]],
 /* desde 28/12/2026: whey no lugar do leite em pó e da granola (chave refeição@dia) */
 cr3:[],cr4:null,
 's2@2027-01-02':[['leite',250],['banana',100],['wheyps',30]]
};

(async()=>{
 const srv=await servidor(),porta=srv.address().port;
 const b=await chromium.launch();const pg=await b.newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
 await pg.goto(`http://127.0.0.1:${porta}/dieta/index.html`,{waitUntil:'load'});await pg.waitForTimeout(600);
 const hist=fs.existsSync(HIST)?JSON.parse(fs.readFileSync(HIST,'utf8')):null;
 const R=await pg.evaluate(([BASES,hist])=>{
  const D=window.__D,F=D.FOODS,falhas=[],avisos=[],n={};const r=Math.round,ok=(c,msg)=>{if(!c)falhas.push(msg)};
  const conta=k=>{n[k]=(n[k]||0)+1};
  const vazio=()=>({since:'2026-11-01',days:{},tr:{},ex:{},med:{},agua:{},q:{}});
  const fresh=()=>D.setState(vazio());
  const mac=(f,g)=>{const x=F[f];return{k:x.k*g/100,p:x.p*g/100,g:x.g*g/100,c:x.c*g/100}};
  const soma=(a,b)=>{a.k+=b.k;a.p+=b.p;a.g+=b.g;a.c+=b.c;return a};const z=()=>({k:0,p:0,g:0,c:0});
  const fmt=t=>[t.k,t.p,t.g,t.c].map(r).join('/');
  /* 1. alimentos */
  Object.keys(F).forEach(f=>{const x=F[f];if(['nada','cerveja'].includes(f))return;const calc=4*x.p+4*x.c+9*x.g;conta('alimentos');
    ok(Math.abs(calc-x.k)<=Math.max(8,x.k*0.13), /* 13%: a TACO conta a fibra no carbo (banana: 98 kcal, conta dá 110) */`alimento ${f}: ${x.k} kcal na tabela, ${r(calc)} pela conta 4P+4C+9G`)});
  const DIAS={semana:'2026-12-16',sabado:'2026-12-19',domingo:'2026-12-20',salada:'2026-12-28',secar:'2026-12-29',secar31:'2026-12-31',semana2:'2027-01-04',sabado2:'2027-01-02'};
  /* desde 01/01/2027 a meta é 2.200 (semana2/sabado2); 31/12: treinão às 8h e ceia livre estimada; antes: com o whey (desde 28/12/2026) a proteína subiu um pouco; secar: 2.000 kcal de 28 a 31/12 */
  const FAIXA={semana:[2385,2415,180,195],sabado:[2385,2415,160,180],domingo:[2385,2415,165,185],salada:[1985,2015,175,195],secar:[1985,2015,180,198],secar31:[2310,2345,165,180],semana2:[2185,2215,188,200],sabado2:[2185,2215,163,178]};
  for(const [tipo,key] of Object.entries(DIAS)){
   fresh();const plan=D.planFor(key),T=D.targetFor(key),f=FAIXA[tipo];
   /* 3. metas */
   ok(T.k>=f[0]&&T.k<=f[1],`${tipo}: meta de ${T.k} kcal fora de ${f[0]}–${f[1]}`);ok(T.p>=f[2]&&T.p<=f[3],`${tipo}: proteína ${T.p} g fora de ${f[2]}–${f[3]}`);conta('metas');
   /* 4. sem trocas */
   const P0=D.previsto(key);ok(Math.abs(P0.k-T.k)<=10&&Math.abs(P0.p-T.p)<=3,`${tipo}: sem trocas o previsto (${fmt(P0)}) difere da meta (${fmt(T)})`);
   /* 2 e 5. bases e refeições refeitas à parte */
   plan.forEach(m=>{const sl=D.slotsDe(m,key);if(!sl)return;const base=D.baseDe(m,key);
     const bk=(m.id+'@'+key) in BASES?m.id+'@'+key:m.id;
     if(bk in BASES){const lista=BASES[bk];const esp=(lista||[]).reduce((a,[fd,g])=>soma(a,mac(fd,g)),z());const bb=base||z();conta('bases');
       ok(Math.abs(bb.k-esp.k)<=4&&Math.abs(bb.p-esp.p)<=1.5&&Math.abs(bb.g-esp.g)<=1.5&&Math.abs(bb.c-esp.c)<=2,`${m.id}: base digitada ${fmt(bb)} ≠ alimentos listados ${fmt(esp)}`)}
     const t=soma(z(),base?{k:base.k-(D.semAzDe(key,m)&&base.az?F.azeite.k*base.az*0.92/100:0),p:base.p,g:base.g-(D.semAzDe(key,m)&&base.az?base.az*0.92:0),c:base.c}:z());
     sl.forEach(s=>{const q=D.qtyOf(key,m,s);soma(t,mac(q.food,q.g))});const mm=D.mealMac(m,key);conta('refeições');
     ok(Math.abs(mm.k-t.k)<=1.5&&Math.abs(mm.p-t.p)<=1.5&&Math.abs(mm.g-t.g)<=1.5&&Math.abs(mm.c-t.c)<=1.5,`${tipo} ${m.id}: painel mostra ${fmt(mm)}, conta refeita dá ${fmt(t)}`)});
   /* lista de trocas */
   const trocas=[];plan.forEach(m=>{if(m.vars)m.vars.slice(1).forEach(v=>trocas.push([[m.id,'_v',v.id]]));
     const sl=m.vars?m.vars[0].slots:D.slotsDe(m,key);if(sl)sl.forEach(s=>D.opts(s).slice(1).forEach(o=>trocas.push([[m.id,s.id,o.food]])))});
   const pares=[];for(let i=0;i<trocas.length;i++)for(let j=i+1;j<trocas.length;j++){const A=trocas[i][0],B=trocas[j][0];if(A[0]===B[0])continue;pares.push([A,B])}
   const fixos=()=>{const o={};plan.forEach(m=>(D.slotsDe(m,key)||[]).forEach(s=>{if(s.fixa)o[m.id+'.'+s.id]=D.escolha(key,m,s)}));return o};
   const checa=(lista,rot,extra)=>{fresh();lista.forEach(([mid,sid,f])=>D.setTroca(key,mid,sid,f));
     if(extra){const st=D.getState();st.ex[key]=[{f:'chocolate',g:extra,id:1}];D.setState(st);rot+=' + extra de '+extra+' g de chocolate'}
     const T2=D.targetFor(key),t=D.previsto(key),aj=D.ajuste(key),flag=!!(aj.info&&(aj.info.flag.a||aj.info.flag.b));conta('trocas');
     const dk=t.k-T2.k,dp=t.p-T2.p;
     /* 6. fecha ou avisa */
     if(Math.abs(dk)>25||Math.abs(dp)>5){ok(flag,`${tipo} ${rot}: dia fica ${r(dk)} kcal / ${r(dp)} g de proteína fora da meta SEM aviso`);if(flag)conta('trocas com aviso')}
     /* 7. trocadas e fixas não mudam */
     plan.forEach(m=>{const sl=D.slotsDe(m,key)||[];const trocada=lista.some(x=>x[0]===m.id);
       sl.forEach(s=>{const q=D.qtyOf(key,m,s),e=D.escolha(key,m,s);
         if(s.fixa)ok(q.food===e.food&&q.g===e.g,`${tipo} ${rot}: ${m.id}.${s.id} era ${e.food} ${e.g} g e virou ${q.g} g (pão do lanche, doce e complemento não podem mudar)`);
         ok(q.food===e.food,`${tipo} ${rot}: ${m.id}.${s.id} trocou de alimento sozinho (${e.food} → ${q.food})`);
         /* trocada só muda se alguma não trocada já estiver no piso (as não trocadas absorvem primeiro) */
         if(trocada&&!s.fixa&&q.g!==e.g){const aj=D.ajuste(key);ok(!!(aj.info),`${tipo} ${rot}: ${m.id} trocada mudou sem ajuste`)}
         /* 10. plausível */
         if(q.food!=='nada'){ok(q.g>=5&&q.g<=800,`${tipo} ${rot}: ${m.id} com ${q.g} g de ${q.food}`);
           if(!s.fixa)ok(q.g>=e.g*0.38,`${tipo} ${rot}: ${m.id}.${s.id} caiu para ${q.g} g (plano ${e.g} g), abaixo do piso de 40%`)}
         if(F[q.food].un)ok(q.g/F[q.food].un<=8,`${tipo} ${rot}: ${m.id} com ${q.g/F[q.food].un} unidades de ${q.food}`)})})};
   trocas.forEach(l=>checa(l,l.map(x=>x.join('=')).join(' + ')));
   /* o caso de 15/12/2026: extra lançado com marmitas trocadas (não podem mudar) */
   [20,60,120].forEach(ex=>trocas.forEach(l=>checa(l,l.map(x=>x.join('=')).join(' + '),ex)));
   pares.forEach(l=>checa(l,l.map(x=>x.join('=')).join(' + ')));
   /* 14. o que é oferecido fecha o dia (simula o uso: só toca em botão visível) */
   const LIM=F&&(tipo==='domingo'?35:25);const ocultas=new Set();
   const fecha=(rot)=>{const T2=D.targetFor(key),t=D.previsto(key);conta('oferecidas');
     ok(Math.abs(t.k-T2.k)<=25&&Math.abs(t.p-T2.p)<=5&&t.g<=T2.g+LIM,`${tipo} ${rot}: troca oferecida deixa o dia em ${fmt(t)} (meta ${fmt(T2)})`)};
   for(const [A] of trocas){fresh();if(!D.oferecida(key,A[0],A[1],A[2])){ocultas.add(A.join('='));continue}D.setTroca(key,A[0],A[1],A[2]);fecha(A.join('='))}
   for(const [A,B] of pares){fresh();if(!D.oferecida(key,A[0],A[1],A[2]))continue;D.setTroca(key,A[0],A[1],A[2]);
     if(!D.oferecida(key,B[0],B[1],B[2]))continue;D.setTroca(key,B[0],B[1],B[2]);fecha(A.join('=')+' + '+B.join('='))}
   /* com café e almoço marcados */
   for(const [A,B] of pares.filter((_,i)=>i%3===0)){fresh();const com=plan.filter(m=>D.slotsDe(m,key));if(!D.oferecida(key,A[0],A[1],A[2]))continue;D.setTroca(key,A[0],A[1],A[2]);
     D.setMeal(key,com[0].id,true);D.setMeal(key,com[1].id,true);if(!D.oferecida(key,B[0],B[1],B[2]))continue;D.setTroca(key,B[0],B[1],B[2]);fecha(A.join('=')+' + marcadas + '+B.join('='))}
   avisos.push(tipo+': trocas escondidas no dia sem trocas: '+([...ocultas].join(', ')||'nenhuma'));
   /* 8b. travadas ("Já preparei") não mudam: trava as duas primeiras com trocas, lança extra e troca depois */
   for(const l of trocas.concat(pares).filter((_,i)=>i%5===0)){
     fresh();l.forEach(([mid,sid,f])=>D.setTroca(key,mid,sid,f));const com=plan.filter(m=>D.slotsDe(m,key));
     let tv=com.slice(1,3).filter(m=>m!==com[com.length-1]);if(!tv.length)tv=com.slice(0,1);/* a última recebe uma troca depois, então não é travada */tv.forEach(m=>D.travar(key,m.id,true));const antes=tv.map(m=>JSON.stringify(D.slotsDe(m,key).map(s=>D.qtyOf(key,m,s)))+D.mealMac(m,key).k);
     [20,60,150].forEach(ex=>{const st=D.getState();st.ex[key]=[{f:'chocolate',g:ex,id:1}];D.setState(st);
       const ult=com[com.length-1];const sl=D.slotsDe(ult,key);if(sl&&sl[0]){const o=D.opts(sl[0]);if(o[1])D.setTroca(key,ult.id,sl[0].id,o[1].food)}
       const dep=tv.map(m=>JSON.stringify(D.slotsDe(m,key).map(s=>D.qtyOf(key,m,s)))+D.mealMac(m,key).k);conta('travadas');
       ok(JSON.stringify(antes)===JSON.stringify(dep),`${tipo} ${l.map(x=>x.join('=')).join(' + ')} + extra ${ex} g: refeição travada mudou (${antes} → ${dep})`)});
     /* marcar e desmarcar uma travada mantém a trava */
     D.setMeal(key,tv[0].id,true);D.setMeal(key,tv[0].id,false);ok(D.travada(key,tv[0]),`${tipo}: desmarcar tirou a trava de ${tv[0].id}`);
     const st2=D.getState(),volta=D.norm(JSON.parse(JSON.stringify(st2)));ok(JSON.stringify(volta.q[key]||{})===JSON.stringify(st2.q[key]||{}),`${tipo}: salvar/recarregar perdeu a trava`);
   }
   /* 8. marcadas não mudam e 9. marcar tudo = previsto */
   for(const l of trocas.concat(pares).filter((_,i)=>i%7===0)){
     fresh();l.forEach(([mid,sid,f])=>D.setTroca(key,mid,sid,f));const ordem=plan.map(m=>m.id);
     const prim=ordem[1];D.setMeal(key,ordem[0],true);D.setMeal(key,prim,true);const antes=[D.mealMac(plan[0],key),D.mealMac(plan[1],key)];
     const st=D.getState();(st.ex[key]=st.ex[key]||[]).push({f:'chocolate',g:40,id:1});D.setState(st);
     const ult=plan[plan.length-1];const sl=D.slotsDe(ult,key);if(sl&&sl[0]){const o=D.opts(sl[0]);if(o[1])D.setTroca(key,ult.id,sl[0].id,o[1].food)}
     const depois=[D.mealMac(plan[0],key),D.mealMac(plan[1],key)];conta('marcadas');
     ok(JSON.stringify(antes)===JSON.stringify(depois),`${tipo}: refeição marcada mudou depois de extra/troca (${JSON.stringify(antes)} → ${JSON.stringify(depois)})`);
     const prev=D.previsto(key);plan.forEach(m=>{if(!D.feito(key,m))D.setMeal(key,m.id,true)});const s=D.dayStats(key);
     /* até 25 kcal (a mesma folga da meta): ao marcar, a sobra do arredondamento (passos de 5 g) é redistribuída entre as que faltam */
     ok(Math.abs(s.k-prev.k)<=25&&Math.abs(s.p-prev.p)<=3,`${tipo} ${l.map(x=>x.join('=')).join(' + ')}: previsto ${fmt(prev)} mas marcando tudo deu ${fmt(s)}`);
     /* 11. salvar e recarregar */
     const st2=D.getState(),volta=D.norm(JSON.parse(JSON.stringify(st2)));
     ok(JSON.stringify(volta.tr[key]||{})===JSON.stringify(st2.tr[key]||{})&&JSON.stringify(volta.q[key]||{})===JSON.stringify(st2.q[key]||{}),`${tipo}: salvar/recarregar perdeu escolhas (${JSON.stringify(st2.tr[key])} / ${JSON.stringify(st2.q[key])})`);
   }
  }
  /* 13. flexibilidade: troca o carbo (arroz) e a proteína (ovo/frango) das principais; o dia tem de fechar */
  for(const [key,lista] of [['2026-12-16',[['m2','carb','arroz'],['m3','carb','arroz'],['m3','prot','ovo'],['m4','carb','arroz'],['m6','carb','arroz']]],
     ['2026-12-16',[['m2','carb','arroz'],['m3','carb','arroz'],['m4','carb','batatadoce'],['m4','prot','atum'],['m6','carb','cuscuz'],['m6','prot','tilapia']]],
     ['2026-12-19',[['s1','carb','arroz'],['s3','carb','arroz'],['s3','prot','carne'],['s5','carb','arroz']]],
     ['2026-12-20',[['d7','_v','pizza'],['d9','_v','churrasco']]],
     ['2026-12-29',[['c2','carb','pao'],['c3','carb','arroz'],['c3','prot','ovo'],['c4','prot','almondega'],['c6','carb','arroz']]],
     ['2026-12-31',[['cr3','carb','pao'],['cr3','prot','frango'],['cr4','carb','arroz'],['cr4','prot','carneassada']]],
     ['2027-01-04',[['m2','carb','pao'],['m3','carb','arroz'],['m4','prot','ovo'],['m5','prot','wheyps'],['m6','carb','batata']]],
     ['2026-12-28',[['c3x','prot','ovo'],['c4x','prot','frango'],['c6x','carb','arroz']]]]){
    fresh();lista.forEach(([mid,sid,f])=>D.setTroca(key,mid,sid,f));const T=D.targetFor(key),t=D.previsto(key);conta('flexibilidade');
    ok(Math.abs(t.k-T.k)<=25&&Math.abs(t.p-T.p)<=5,`flexibilidade ${key} ${JSON.stringify(lista)}: dia fica ${fmt(t)} (meta ${fmt(T)})`)}
  /* 12. histórico */
  fresh();const atual={};for(let d=new Date(2026,10,1);d<new Date(2026,11,15);d.setDate(d.getDate()+1)){
    const k=d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0');const T=D.targetFor(k);atual[k]=[T.k,T.p,T.g,T.c]}
  if(hist){Object.keys(hist).forEach(k=>{conta('dias passados');ok(JSON.stringify(hist[k])===JSON.stringify(atual[k]),`dia passado ${k}: meta era ${hist[k]} e agora é ${atual[k]}`)})}
  return{falhas,n,atual,avisos};
 },[BASES,hist]);
 await b.close();srv.close();
 if(!hist){fs.writeFileSync(HIST,JSON.stringify(R.atual,null,0).replace(/\],/g,'],\n'));console.log('Histórico gravado em testes/dieta-historico.json.')}
 errs.forEach(e=>R.falhas.push('erro de JavaScript na página: '+e));
 R.avisos.forEach(a=>console.log(a));
 console.log('Conferido: '+Object.entries(R.n).map(([k,v])=>v+' '+k).join(', ')+'.');
 if(R.falhas.length){const u=[...new Set(R.falhas)];console.log('\nFALHOU ('+u.length+'):');u.slice(0,40).forEach(f=>console.log(' - '+f));process.exit(1)}
 console.log('Tudo certo: nenhuma falha.');
})().catch(e=>{console.error(e);process.exit(1)});
