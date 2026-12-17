"""Trilingual page for ARA 1134 (EN default, PT, ES)."""
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1134 — Posture Plan</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 520px at 8% -10%,#0c4a6e,transparent),radial-gradient(850px 520px at 112% 112%,#064e3b,transparent),#04121f;color:#e8f7ff}
.wrap{max-width:1180px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#bae6fd;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#38bdf8,#34d399);color:#04202e}
h1{font-size:clamp(30px,5vw,54px);margin:18px 0 4px}.sub{color:#a5d8f5;max-width:740px;line-height:1.55}
.grid{display:grid;grid-template-columns:1.35fr 1fr;gap:18px;margin-top:22px}@media(max-width:880px){.grid{grid-template-columns:1fr}}
.card{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:26px;padding:22px;backdrop-filter:blur(14px);min-width:0}
.ramp{display:flex;align-items:flex-end;gap:8px;height:300px;padding-top:34px}
.step{flex:1 1 0;min-width:0;border:0;cursor:pointer;border-radius:14px 14px 6px 6px;color:#04202e;font-weight:800;display:flex;flex-direction:column;justify-content:flex-start;align-items:center;padding:8px 2px;transition:filter .15s,transform .15s}
.step:hover{filter:brightness(1.15)}.step.sel{outline:3px solid #fff;transform:translateY(-6px)}
.step b{font-size:clamp(14px,2.4vw,22px)}.step span{font-size:11px;opacity:.75}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:14px}
.kpi{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:20px;padding:16px;min-width:0}
.kpi b{font-size:30px;display:block}.kpi span{color:#a5d8f5;font-size:12px;text-transform:uppercase;letter-spacing:.08em}
.chip{display:inline-block;margin:4px 6px 0 0;padding:7px 13px;border-radius:999px;background:rgba(56,189,248,.16);border:1px solid rgba(52,211,153,.45);font-weight:600}
.warn{border-left:4px solid #34d399;background:rgba(52,211,153,.1);border-radius:12px;padding:10px 14px;margin-top:9px;line-height:1.5}
.warn.hot{border-color:#fbbf24;background:rgba(251,191,36,.12)}
form{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px}
label{display:flex;flex-direction:column;gap:6px;font-weight:600;color:#bae6fd}
input,select{border-radius:14px;border:1px solid rgba(255,255,255,.22);background:#03101c;color:#e8f7ff;padding:11px 13px;font-size:16px;min-width:0}
.check{flex-direction:row;align-items:center;gap:10px}.check input{width:20px;height:20px}
.btn{border:0;border-radius:999px;padding:13px 26px;font-weight:800;background:linear-gradient(90deg,#38bdf8,#34d399);color:#04202e;cursor:pointer;margin-top:16px}
.note{color:#93c9e8;font-size:14px;line-height:1.6;margin-top:16px}
.status{display:inline-block;padding:7px 15px;border-radius:999px;font-weight:800;background:linear-gradient(90deg,#38bdf8,#34d399);color:#04202e}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1134</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="grid">
<section class="card"><h2 data-i18n="ramp"></h2><div class="ramp" id="ramp"></div>
<p class="note" data-i18n="ramphint"></p>
<h3><span data-i18n="selected_week"></span> <span id="sel-week">–</span></h3>
<div id="sel-detail"></div><div id="sel-ex"></div></section>
<section class="card"><h2 data-i18n="indicators"></h2>
<p><span class="status" id="status">–</span></p>
<div class="kpis">
<div class="kpi"><span data-i18n="start"></span><b id="k-start">–</b></div>
<div class="kpi"><span data-i18n="final"></span><b id="k-final">–</b></div>
<div class="kpi"><span data-i18n="goal"></span><b id="k-goal">–</b></div>
<div class="kpi"><span data-i18n="total_plan"></span><b id="k-total">–</b></div>
</div><p class="note" id="reached"></p><div id="warnings"></div></section>
</div>
<section class="card" style="margin-top:18px"><h2 data-i18n="build"></h2>
<form id="form">
<label><span data-i18n="current"></span><input id="f-current" type="number" min="1" max="180" step="0.5" value="10"></label>
<label><span data-i18n="goal_input"></span><input id="f-goal" type="number" min="1" max="180" step="0.5" value="18"></label>
<label><span data-i18n="weeks_input"></span><input id="f-weeks" type="number" min="1" max="52" value="8"></label>
<label><span data-i18n="sessions_input"></span><input id="f-sessions" type="number" min="1" max="7" value="4"></label>
<label><span data-i18n="focus"></span><select id="f-focus">
<option value="neck" data-i18n="focus_neck"></option>
<option value="back" data-i18n="focus_back" selected></option>
<option value="hips" data-i18n="focus_hips"></option>
<option value="general" data-i18n="focus_general"></option></select></label>
<label><span data-i18n="pain"></span><input id="f-pain" type="number" min="0" max="10" step="1" value="3"></label>
<label class="check"><input id="f-warning" type="checkbox"><span data-i18n="warning_sign"></span></label>
</form>
<button class="btn" id="run" data-i18n="build_btn"></button><p id="msg" class="note"></p></section>
<p class="note"><strong data-i18n="disclaimer_title"></strong> <span data-i18n="limits"></span></p></div>
<script>
const I18N={
en:{title:"Posture Plan",subtitle:"A gradual blue-green ramp for posture and mobility, week by week — small steps up, never a leap, private and offline.",ramp:"Weekly ramp",ramphint:"Click a step to see that week. Height is minutes per session; the cap is +10% a week (+5% with moderate pain, no progress with high pain or warning signs).",selected_week:"Week",indicators:"Plan indicators",start:"Start min",final:"Final min",goal:"Goal min",total_plan:"Total plan min",build:"Build your plan",build_btn:"Build plan",current:"Current minutes per session",goal_input:"Goal minutes per session",weeks_input:"Weeks",sessions_input:"Sessions per week",focus:"Focus",pain:"Pain level (0–10)",warning_sign:"Warning sign: numbness, tingling or weakness",focus_neck:"Neck",focus_back:"Back",focus_hips:"Hips",focus_general:"General",status_progress:"Progressing gently",status_cautious:"Cautious — slower ramp",status_hold:"Hold — do not progress",minutes_per_session:"min per session",weekly_total:"min this week",sessions:"sessions",exercises:"Gentle exercises",reached:"Goal reached in week",not_reached:"Goal not reached yet; extra weeks at this pace",warn_see_professional:"Do not progress yet: please see a health professional before advancing this plan.",warn_high_pain:"Pain is high (7 or more on the 0–10 scale).",warn_warning_sign:"A warning sign was reported (numbness, tingling or weakness).",warn_stop_if_pain:"Stop if it hurts; pain is a signal, not a target.",warn_gentle_range:"Stay in a gentle, comfortable range of motion.",warn_caution_slow:"Moderate pain: the ramp is capped at +5% per week.",warn_goal_not_reached:"The goal needs more weeks than planned at this safe pace.",disclaimer_title:"Health disclaimer:",limits:"This is a gradual planning aid, not a prescription, and it does not replace a health professional. With persistent or intense pain, numbness or weakness, seek professional care. Stop any exercise that hurts.",ok:"Plan updated.",err:"Invalid input — check the numbers (goal must be at least the current minutes).",ex_neck_tilts:"Neck tilts",ex_chin_tucks:"Chin tucks",ex_shoulder_rolls:"Shoulder rolls",ex_scapular_squeeze:"Scapular squeeze",ex_cat_cow:"Cat–cow",ex_bird_dog:"Bird–dog",ex_glute_bridge:"Glute bridge",ex_thoracic_rotation:"Thoracic rotation",ex_hip_flexor_stretch:"Hip flexor stretch",ex_clamshell:"Clamshell",ex_ninety_ninety:"90/90 hip switches",ex_wall_angels:"Wall angels",ex_standing_march:"Standing march"},
pt:{title:"Plano de Postura",subtitle:"Uma rampa gradual azul e verde para postura e mobilidade, semana a semana — passos pequenos, nunca um salto, privado e offline.",ramp:"Rampa semanal",ramphint:"Clique num degrau para ver a semana. A altura é minutos por sessão; o teto é +10% por semana (+5% com dor moderada, sem progredir com dor alta ou sinais de alerta).",selected_week:"Semana",indicators:"Indicadores do plano",start:"Início min",final:"Final min",goal:"Meta min",total_plan:"Total do plano min",build:"Monte seu plano",build_btn:"Montar plano",current:"Minutos atuais por sessão",goal_input:"Meta de minutos por sessão",weeks_input:"Semanas",sessions_input:"Sessões por semana",focus:"Foco",pain:"Nível de dor (0–10)",warning_sign:"Sinal de alerta: dormência, formigamento ou fraqueza",focus_neck:"Pescoço",focus_back:"Costas",focus_hips:"Quadril",focus_general:"Geral",status_progress:"Progredindo com calma",status_cautious:"Cautela — rampa mais lenta",status_hold:"Pausa — não progredir",minutes_per_session:"min por sessão",weekly_total:"min nesta semana",sessions:"sessões",exercises:"Exercícios suaves",reached:"Meta alcançada na semana",not_reached:"Meta ainda não alcançada; semanas extras neste ritmo",warn_see_professional:"Não avance ainda: procure um profissional de saúde antes de progredir neste plano.",warn_high_pain:"A dor está alta (7 ou mais na escala de 0–10).",warn_warning_sign:"Foi informado um sinal de alerta (dormência, formigamento ou fraqueza).",warn_stop_if_pain:"Pare se doer; dor é sinal, não meta.",warn_gentle_range:"Fique numa amplitude de movimento suave e confortável.",warn_caution_slow:"Dor moderada: a rampa fica limitada a +5% por semana.",warn_goal_not_reached:"A meta precisa de mais semanas do que o planejado neste ritmo seguro.",disclaimer_title:"Ressalva de saúde:",limits:"Isto é um apoio gradual de planejamento, não é prescrição e não substitui um profissional de saúde. Com dor persistente ou intensa, dormência ou fraqueza, procure atendimento profissional. Pare qualquer exercício que doer.",ok:"Plano atualizado.",err:"Entrada inválida — confira os números (a meta deve ser pelo menos os minutos atuais).",ex_neck_tilts:"Inclinações do pescoço",ex_chin_tucks:"Retração do queixo",ex_shoulder_rolls:"Rotações de ombro",ex_scapular_squeeze:"Aperto escapular",ex_cat_cow:"Gato–vaca",ex_bird_dog:"Bird–dog",ex_glute_bridge:"Ponte de glúteos",ex_thoracic_rotation:"Rotação torácica",ex_hip_flexor_stretch:"Alongamento do flexor do quadril",ex_clamshell:"Concha (clamshell)",ex_ninety_ninety:"Troca 90/90 do quadril",ex_wall_angels:"Anjos na parede",ex_standing_march:"Marcha em pé"},
es:{title:"Plan de Postura",subtitle:"Una rampa gradual azul y verde para postura y movilidad, semana a semana — pasos pequeños, nunca un salto, privado y sin conexión.",ramp:"Rampa semanal",ramphint:"Haz clic en un escalón para ver la semana. La altura es minutos por sesión; el tope es +10% por semana (+5% con dolor moderado, sin progresar con dolor alto o señales de alerta).",selected_week:"Semana",indicators:"Indicadores del plan",start:"Inicio min",final:"Final min",goal:"Meta min",total_plan:"Total del plan min",build:"Crea tu plan",build_btn:"Crear plan",current:"Minutos actuales por sesión",goal_input:"Meta de minutos por sesión",weeks_input:"Semanas",sessions_input:"Sesiones por semana",focus:"Enfoque",pain:"Nivel de dolor (0–10)",warning_sign:"Señal de alerta: entumecimiento, hormigueo o debilidad",focus_neck:"Cuello",focus_back:"Espalda",focus_hips:"Cadera",focus_general:"General",status_progress:"Progresando con calma",status_cautious:"Precaución — rampa más lenta",status_hold:"Pausa — no progresar",minutes_per_session:"min por sesión",weekly_total:"min esta semana",sessions:"sesiones",exercises:"Ejercicios suaves",reached:"Meta alcanzada en la semana",not_reached:"Meta aún no alcanzada; semanas extra a este ritmo",warn_see_professional:"No avances todavía: consulta a un profesional de salud antes de progresar en este plan.",warn_high_pain:"El dolor es alto (7 o más en la escala de 0–10).",warn_warning_sign:"Se informó una señal de alerta (entumecimiento, hormigueo o debilidad).",warn_stop_if_pain:"Detente si duele; el dolor es una señal, no una meta.",warn_gentle_range:"Mantente en un rango de movimiento suave y cómodo.",warn_caution_slow:"Dolor moderado: la rampa se limita a +5% por semana.",warn_goal_not_reached:"La meta necesita más semanas de las planeadas a este ritmo seguro.",disclaimer_title:"Aviso de salud:",limits:"Esto es una ayuda gradual de planificación, no es una prescripción y no sustituye a un profesional de salud. Con dolor persistente o intenso, entumecimiento o debilidad, busca atención profesional. Detén cualquier ejercicio que duela.",ok:"Plan actualizado.",err:"Entrada no válida — revisa los números (la meta debe ser al menos los minutos actuales).",ex_neck_tilts:"Inclinaciones del cuello",ex_chin_tucks:"Retracción del mentón",ex_shoulder_rolls:"Rotaciones de hombro",ex_scapular_squeeze:"Apriete escapular",ex_cat_cow:"Gato–vaca",ex_bird_dog:"Bird–dog",ex_glute_bridge:"Puente de glúteos",ex_thoracic_rotation:"Rotación torácica",ex_hip_flexor_stretch:"Estiramiento del flexor de cadera",ex_clamshell:"Concha (clamshell)",ex_ninety_ninety:"Cambios 90/90 de cadera",ex_wall_angels:"Ángeles en la pared",ex_standing_march:"Marcha de pie"}};
let lang=localStorage.getItem("ara1134-lang")||"en"; if(!I18N[lang])lang="en";
let data=null,sel=0;
function mix(i,n){const a=[56,189,248],b=[52,211,153],t=n>1?i/(n-1):0;
 return "rgb("+a.map((v,k)=>Math.round(v+(b[k]-v)*t)).join(",")+")";}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
function render(){const d=data,t=I18N[lang],max=Math.max(d.input.goal_minutes,d.final_minutes);
 document.getElementById("status").textContent=t["status_"+d.status];
 document.getElementById("k-start").textContent=d.input.current_minutes;
 document.getElementById("k-final").textContent=d.final_minutes;
 document.getElementById("k-goal").textContent=d.input.goal_minutes;
 document.getElementById("k-total").textContent=d.total_plan_minutes;
 document.getElementById("reached").textContent=d.goal_reached_week?
   t.reached+" "+d.goal_reached_week:
   (d.extra_weeks_to_goal!=null?t.not_reached+": +"+d.extra_weeks_to_goal:"");
 document.getElementById("ramp").innerHTML=d.weeks.map((w,i)=>
  '<button class="step'+(i===sel?" sel":"")+'" data-i="'+i+'" style="height:'+
  Math.max(18,w.minutes_per_session/max*100)+'%;background:'+mix(i,d.weeks.length)+
  '"><b>'+w.minutes_per_session+'</b><span>'+t.selected_week+" "+w.week+"</span></button>").join("");
 const w=d.weeks[sel];
 document.getElementById("sel-week").textContent=w.week;
 document.getElementById("sel-detail").innerHTML="<strong>"+w.minutes_per_session+" "+t.minutes_per_session+
  "</strong> · "+w.sessions+" "+t.sessions+" · "+w.weekly_total_minutes+" "+t.weekly_total;
 document.getElementById("sel-ex").innerHTML="<p class='note'>"+t.exercises+"</p>"+
  w.exercises.map(c=>'<span class="chip">'+t["ex_"+c]+"</span>").join("");
 document.getElementById("warnings").innerHTML=d.warnings.map(c=>
  '<div class="warn'+((c==="see_professional"||c==="high_pain"||c==="warning_sign")?" hot":"")+'">'+
  t["warn_"+c]+"</div>").join("");
 document.querySelectorAll("[data-i]").forEach(e=>e.onclick=()=>{sel=+e.dataset.i;render();});}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1134-lang",lang);apply();});
document.getElementById("run").onclick=async()=>{const body={
 current_minutes:+document.getElementById("f-current").value,
 goal_minutes:+document.getElementById("f-goal").value,
 weeks:+document.getElementById("f-weeks").value,
 sessions_per_week:+document.getElementById("f-sessions").value,
 focus:document.getElementById("f-focus").value,
 pain_level:+document.getElementById("f-pain").value,
 warning_sign:document.getElementById("f-warning").checked};
 try{const r=await fetch("/api/plan",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(body)});
  if(!r.ok)throw 0; data=await r.json(); sel=data.weeks.length-1; render();
  document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;sel=d.weeks.length-1;apply();});
apply();
</script></body></html>
"""
