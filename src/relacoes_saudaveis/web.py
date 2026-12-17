"""Trilingual page for ARA 1194 (EN default, PT, ES)."""
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1194 — Healthy Relationships Plan</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(1000px 560px at 50% 115%,#7c2d3e,transparent),radial-gradient(760px 460px at 8% -10%,#4a1530,transparent),#160812;color:#ffe9e2}
.wrap{max-width:1160px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#ffd9cf;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#ff7a59,#ffb199);color:#2b0d12}
h1{font-size:clamp(28px,5vw,50px);margin:18px 0 4px}.sub{color:#f3b8a6;max-width:760px;line-height:1.55}
.grid{display:grid;grid-template-columns:1.15fr 1fr;gap:18px;margin-top:22px}@media(max-width:860px){.grid{grid-template-columns:1fr}}
.card{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:26px;padding:22px;backdrop-filter:blur(14px)}
.warn{border-color:rgba(255,122,89,.65);background:rgba(124,45,62,.35);margin-top:18px;line-height:1.55}
.sky{position:relative;height:300px;border-radius:20px;overflow:hidden;background:linear-gradient(180deg,#2b1030 0%,#6d2340 55%,#c94f42 82%,#ff8a5c 100%)}
.sun{position:absolute;left:50%;width:150px;height:150px;margin-left:-75px;border-radius:50%;background:radial-gradient(circle at 50% 40%,#ffd9a0,#ff7a59 70%);box-shadow:0 0 70px 24px rgba(255,122,89,.55);transition:bottom .6s ease}
.horizon{position:absolute;left:0;right:0;bottom:0;height:64px;background:linear-gradient(180deg,#24101f,#12060d);border-top:3px solid #ffb199}
.bigpct{position:absolute;left:0;right:0;bottom:6px;text-align:center;font-size:34px;font-weight:800;color:#ffe9e2}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(128px,1fr));gap:14px}
.kpi{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:20px;padding:16px}
.kpi b{font-size:28px;display:block}.kpi span{color:#f3b8a6;font-size:12px;text-transform:uppercase;letter-spacing:.08em}
.step{display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:space-between;padding:12px 15px;border-radius:15px;background:rgba(255,255,255,.06);margin-top:9px;border:1px solid transparent}
.step.done{opacity:.62}.step.done strong{text-decoration:line-through}.step.late{border-color:#ff7a59}
.step label{display:flex;gap:10px;align-items:center;cursor:pointer;min-width:0;flex:1 1 220px}
.step input{width:20px;height:20px;accent-color:#ff7a59;flex:none}
.meta{color:#f3b8a6;font-size:13px}
.bar{display:grid;grid-template-columns:minmax(96px,150px) 1fr 52px;gap:10px;align-items:center;margin-top:10px;font-size:14px}
.track{height:14px;border-radius:999px;background:rgba(255,255,255,.14);overflow:hidden}
.fill{height:100%;border-radius:999px;background:linear-gradient(90deg,#ff7a59,#ffb199)}
textarea{width:100%;min-height:120px;border-radius:16px;border:1px solid rgba(255,255,255,.2);background:#160812;color:#ffe9e2;padding:14px;font-family:monospace}
.btn{border:0;border-radius:999px;padding:12px 22px;font-weight:800;background:linear-gradient(90deg,#ff7a59,#ffb199);color:#2b0d12;cursor:pointer;margin-top:12px}
.note{color:#e8a48f;font-size:14px;line-height:1.55;margin-top:16px}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1194</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<section class="card warn"><strong data-i18n="warning"></strong></section>
<div class="grid">
<section class="card"><h2 data-i18n="horizon"></h2>
<div class="sky"><div class="sun" id="sun"></div><div class="horizon"></div><div class="bigpct" id="bigpct">–</div></div>
<p class="note" data-i18n="horizonhint"></p>
<div class="kpis">
<div class="kpi"><span data-i18n="progress"></span><b id="k-progress">–</b></div>
<div class="kpi"><span data-i18n="donecount"></span><b id="k-done">–</b></div>
<div class="kpi"><span data-i18n="overdue"></span><b id="k-overdue">–</b></div>
<div class="kpi"><span data-i18n="duesoon"></span><b id="k-soon">–</b></div></div>
<h2 data-i18n="nextstep"></h2><p id="next" class="note" style="margin-top:0"></p>
<h2 data-i18n="areas"></h2><div id="areas"></div></section>
<section class="card"><h2 data-i18n="steps"></h2><p class="note" data-i18n="stepshint"></p><div id="steps"></div></section>
</div>
<section class="card" style="margin-top:18px"><h2 data-i18n="try"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="analyze"></button><p id="msg" class="note"></p></section>
<p class="note" data-i18n="limits"></p></div>
<script>
const I18N={
en:{title:"Healthy Relationships Plan",subtitle:"A sunset planner for small, kind action steps — weighted progress, overdue steps and the next recommended move, private and offline.",warning:"Educational planner only: it does not replace therapy or a professional. If there is violence, abuse or risk, seek professional help and local emergency services.",horizon:"Sunset horizon",horizonhint:"The sun rises with your weighted progress (priority counts more).",progress:"Weighted progress",donecount:"Steps done",overdue:"Overdue",duesoon:"Due in 7 days",nextstep:"Next recommended step",areas:"Progress by area",steps:"Action steps",stepshint:"Tick a step to mark it done and recompute the plan locally.",try:"Plan your own steps",tryhint:"Paste JSON like the example ({\\"steps\\":[...]}) and analyze locally.",analyze:"Analyze",limits:"Honest limits: an educational action planner with fictional demo data. It does not replace therapy or a professional; in violence, abuse or risk, seek professional help and local emergency services.",communication:"Communication",trust:"Trust",quality_time:"Quality time",boundaries:"Boundaries",repair:"Repair",gratitude:"Gratitude",priority:"priority",effort:"effort",due:"due",late:"overdue",score:"score",none:"All steps done.",ok:"Plan updated.",err:"Invalid JSON or steps."},
pt:{title:"Plano de Relações Saudáveis",subtitle:"Planejador pôr do sol de passos pequenos e gentis — progresso ponderado, passos atrasados e o próximo movimento recomendado, privado e offline.",warning:"Planejador educacional: não substitui terapia nem profissional. Em violência, abuso ou risco, procure ajuda profissional e serviços locais de emergência.",horizon:"Horizonte do pôr do sol",horizonhint:"O sol sobe com o seu progresso ponderado (prioridade conta mais).",progress:"Progresso ponderado",donecount:"Passos concluídos",overdue:"Atrasados",duesoon:"Vencem em 7 dias",nextstep:"Próximo passo recomendado",areas:"Progresso por área",steps:"Passos de ação",stepshint:"Marque um passo como concluído e recalcule o plano localmente.",try:"Planeje seus passos",tryhint:"Cole JSON como o exemplo ({\\"steps\\":[...]}) e analise localmente.",analyze:"Analisar",limits:"Limites honestos: planejador educacional de ações com dados fictícios na demo. Não substitui terapia nem profissional; em violência, abuso ou risco, procure ajuda profissional e serviços locais de emergência.",communication:"Comunicação",trust:"Confiança",quality_time:"Tempo de qualidade",boundaries:"Limites",repair:"Reparação",gratitude:"Gratidão",priority:"prioridade",effort:"esforço",due:"prazo",late:"atrasado",score:"pontos",none:"Todos os passos concluídos.",ok:"Plano atualizado.",err:"JSON ou passos inválidos."},
es:{title:"Plan de Relaciones Saludables",subtitle:"Planificador atardecer de pasos pequeños y amables — progreso ponderado, pasos atrasados y el siguiente movimiento recomendado, privado y sin conexión.",warning:"Planificador educativo: no sustituye la terapia ni a un profesional. Ante violencia, abuso o riesgo, busca ayuda profesional y servicios locales de emergencia.",horizon:"Horizonte del atardecer",horizonhint:"El sol sube con tu progreso ponderado (la prioridad cuenta más).",progress:"Progreso ponderado",donecount:"Pasos completados",overdue:"Atrasados",duesoon:"Vencen en 7 días",nextstep:"Siguiente paso recomendado",areas:"Progreso por área",steps:"Pasos de acción",stepshint:"Marca un paso como completado y recalcula el plan localmente.",try:"Planifica tus pasos",tryhint:"Pega JSON como el ejemplo ({\\"steps\\":[...]}) y analiza localmente.",analyze:"Analizar",limits:"Límites honestos: planificador educativo de acciones con datos ficticios en la demo. No sustituye la terapia ni a un profesional; ante violencia, abuso o riesgo, busca ayuda profesional y servicios locales de emergencia.",communication:"Comunicación",trust:"Confianza",quality_time:"Tiempo de calidad",boundaries:"Límites",repair:"Reparación",gratitude:"Gratitud",priority:"prioridad",effort:"esfuerzo",due:"plazo",late:"atrasado",score:"puntos",none:"Todos los pasos completados.",ok:"Plan actualizado.",err:"JSON o pasos no válidos."}};
let lang=localStorage.getItem("ara1194-lang")||"en"; if(!I18N[lang])lang="en";
let data=null;
function esc(s){return String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
function render(){const d=data,t=I18N[lang];
 document.getElementById("k-progress").textContent=d.weighted_progress_pct+"%";
 document.getElementById("bigpct").textContent=d.weighted_progress_pct+"%";
 document.getElementById("sun").style.bottom=(18+d.weighted_progress_pct*1.15)+"px";
 document.getElementById("k-done").textContent=d.done_count+"/"+d.count;
 document.getElementById("k-overdue").textContent=d.overdue_count;
 document.getElementById("k-soon").textContent=d.due_soon_count;
 document.getElementById("next").textContent=d.next_step?d.next_step.title+" · "+t[d.next_step.area]+" · "+t.score+" "+d.next_step.score:t.none;
 document.getElementById("areas").innerHTML=Object.entries(d.by_area).map(([a,i])=>
  '<div class="bar"><span>'+esc(t[a])+'</span><div class="track"><div class="fill" style="width:'+i.progress_pct+'%"></div></div><span>'+i.progress_pct+'%</span></div>').join("");
 document.getElementById("steps").innerHTML=d.steps.map((s,i)=>
  '<div class="step'+(s.done?" done":"")+(s.overdue?" late":"")+'"><label><input type="checkbox" data-i="'+i+'"'+(s.done?" checked":"")+'><strong>'+esc(s.title)+'</strong></label>'+
  '<span class="meta">'+esc(t[s.area])+' · '+t.priority+' '+s.priority+' · '+t.effort+' '+s.effort+' · '+t.due+' '+s.due+(s.overdue?' · '+t.late:'')+'</span></div>').join("");
 document.querySelectorAll("[data-i]").forEach(c=>c.onchange=async()=>{const steps=data.steps.map((s,i)=>({title:s.title,area:s.area,priority:s.priority,effort:s.effort,due:s.due,done:i===+c.dataset.i?c.checked:s.done}));
  const r=await fetch("/api/plano",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({steps})});
  if(r.ok){data=await r.json();render();}});}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1194-lang",lang);apply();});
document.getElementById("run").onclick=async()=>{try{const r=await fetch("/api/plano",{method:"POST",headers:{"Content-Type":"application/json"},body:document.getElementById("input").value});
 if(!r.ok)throw 0; data=await r.json(); render(); document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;apply();});
document.getElementById("input").value=JSON.stringify({"steps":[{"title":"Weekly check-in conversation","area":"communication","priority":5,"effort":2,"due":"2026-12-20","done":false}]},null,2);
apply();
</script></body></html>
"""
