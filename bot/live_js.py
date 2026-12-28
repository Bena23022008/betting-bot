"""JavaScript pro živé čárky na stránce tikety.html (každých 15 s přes worker/live-proxy.js).

PitchAPI /matches/{id}/live: přesná jména polí ověřena na záznamu živého zápasu (bot/livetest.py, cap:);
tvar ověřen 19. 12. 2026 (stats = [{key: corners|ShotsOnTarget|fouls…, home, away}], hráči v lineups.*.starters[].stats = [{key, title, value}]);
parser je schválně tolerantní (hledá pole podle názvu), aby drobná změna API stránku nerozbila.
"""

JS = r"""
(function(){
const CFG = window.LIVE_CFG; if(!CFG || !CFG.proxy) return;
const norm = s => (s||'').toString().normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[^a-z ]/g,' ').trim();
const samePlayer = (a,b) => { a=norm(a); b=norm(b); if(!a||!b) return false; if(a===b) return true;
  const la=a.split(/\s+/).pop(), lb=b.split(/\s+/).pop(); return la===lb && (a[0]===b[0] || a.split(' ').length===1 || b.split(' ').length===1); };
const num = v => typeof v==='number' ? v : (typeof v==='string' && v.trim()!=='' && !isNaN(+v) ? +v : null);

function walk(o, fn, depth){ depth=depth||0; if(depth>7||o===null||typeof o!=='object') return;
  fn(o); for(const k in o){ if(o[k] && typeof o[k]==='object') walk(o[k], fn, depth+1); } }

function pick(obj, re){ for(const k in obj){ if(re.test(k)){ const n=num(obj[k]); if(n!==null) return n; } } return null; }

function playerStat(d, name, kind){
  // kind: sot | shots | goals | fouls
  const RE = {sot:/^(shots?_on_(target|goal)|on_target|sot|shotsontarget|shots on target)$/i, shots:/^(shots?|total_shots|shots_total|shots_all|total shots)$/i,
              goals:/^goals?$/i, fouls:/^(fouls?|fouls_committed|fouls_made|fouls committed)$/i}[kind];
  let best=null;
  walk(d, o => {
    const p = (o.player && typeof o.player==='object') ? o.player : o;
    const nm = p.name || p.display_name || p.short_name || o.player_name;
    if(!nm || !samePlayer(nm, name)) return;
    // PitchAPI: stats = [{key, title, value}] → převést na {key: value, title: value}
    const flat = x => Array.isArray(x) ? Object.fromEntries(x.flatMap(s => [[s.key, s.value], [s.title, s.value]])) : (x||{});
    const pools=[o, flat(o.stats), flat(o.stat_line), flat(o.statistics), flat(p.stats)];
    for(const s of pools){ const v=pick(s, RE); if(v!==null && (best===null || v>best)) best=v; }
  });
  return best;
}

function inLineup(d, name){
  for(const side of ['home','away']){ const lu=(d.lineups||{})[side]||{};
    for(const p of (lu.starters||[]).concat(lu.subs||[])) if(samePlayer(p.name, name)) return true; }
  return false;
}

function teamSide(d, tid, teamName){
  const h=d.home_team||{}, a=d.away_team||{};
  if(tid && h.id===tid) return 'home'; if(tid && a.id===tid) return 'away';
  if(teamName){ if(norm(h.name).includes(norm(teamName).split(' ')[0])) return 'home'; if(norm(a.name).includes(norm(teamName).split(' ')[0])) return 'away'; }
  return null;
}

function teamStat(d, re){
  // vrací {home, away} – hledá ve stats (celý zápas, jinak součet poločasů)
  const total={}, halves=[];
  walk(d.stats||[], o => {
    const label = (o.name||o.key||o.type||o.stat||'')+'';
    if(re.test(label) && ('home' in o || 'away' in o)){
      const h=num(o.home), a=num(o.away); if(h===null&&a===null) return;
      const per=(o.period||o.half||'')+''; (/^(1|2|first|second|1h|2h|h1|h2)/i.test(per) ? halves : [total]).push({home:h||0, away:a||0, per});
      if(!/^(1|2|first|second|1h|2h|h1|h2)/i.test(per)) Object.assign(total,{home:h||0,away:a||0});
      return;
    }
    // tvar {period, home:{corners:..}, away:{corners:..}}
    if(o.home && o.away && typeof o.home==='object' && typeof o.away==='object'){
      const h=pick(o.home, re), a=pick(o.away, re); if(h===null&&a===null) return;
      const per=(o.period||o.half||o.name||'')+'';
      if(/^(1|2|first|second|1h|2h|h1|h2)/i.test(per)) halves.push({home:h||0,away:a||0}); else Object.assign(total,{home:h||0,away:a||0});
    }
  });
  if('home' in total) return total;
  if(halves.length) return halves.reduce((s,x)=>({home:s.home+x.home, away:s.away+x.away}),{home:0,away:0});
  return null;
}

function cards(d){
  const c={home:0,away:0}; let any=false;
  for(const e of d.events||[]){
    const t=((e.type||e.event||e.kind||'')+' '+(e.detail||e.card||'')).toLowerCase();
    if(!/card|yellow|red|booking/.test(t)) continue;
    const side = e.side || e.team_side || teamSide(d, e.team_id || (e.team&&e.team.id), null);
    if(side!=='home' && side!=='away') continue;
    any=true; c[side] += (/red/.test(t) ? 2 : 1);
  }
  if(any) return c;
  return teamStat(d, /yellow|card|booking/i);
}

function legValue(d, leg){
  const side = leg.team ? teamSide(d, null, leg.team) : null;
  const both = x => x ? x.home + x.away : null;
  const one = x => x && side ? x[side] : null;
  switch(leg.market){
    case 'player_sot': return inLineup(d, leg.player) ? (playerStat(d, leg.player, 'sot') ?? 0) : playerStat(d, leg.player, 'sot');
    case 'player_shots': return inLineup(d, leg.player) ? (playerStat(d, leg.player, 'shots') ?? 0) : playerStat(d, leg.player, 'shots');
    case 'player_goal': {
      const g=(d.events||[]).filter(e => e.type==='goal' && e.player && samePlayer(e.player.name, leg.player)).length;
      return (g || inLineup(d, leg.player)) ? g : playerStat(d, leg.player, 'goals'); }
    case 'player_fouls': return inLineup(d, leg.player) ? (playerStat(d, leg.player, 'fouls') ?? 0) : playerStat(d, leg.player, 'fouls');
    case 'team_corners': return one(teamStat(d, /corner/i));
    case 'total_corners': return both(teamStat(d, /corner/i));
    case 'team_sot': return one(teamStat(d, /on_?target|sot/i));
    case 'total_sot': return both(teamStat(d, /on_?target|sot/i));
    case 'team_cards': return one(cards(d));
    case 'total_cards': return both(cards(d));
    case 'total_goals': { const h=num(d.score_home), a=num(d.score_away); return h===null?null:h+a; }
    case 'total_fouls': return both(teamStat(d, /^fouls?$/i));
  }
  return null;
}

window.__live = {legValue};  // pro testy
const ST = {};   // lid -> {state: win|loss|open, v}
const MIN = {};  // zápas -> {minute, finished}
for(const [lid, leg] of Object.entries(CFG.legs)) if(leg.result) ST[lid] = {state: leg.result==='void' ? 'win' : leg.result, v: null};

function legState(leg, v, finished){
  const line=parseFloat(leg.line||0.5), over=(leg.side||'over')==='over';
  if(v===null) return 'open';
  if(over) return v>line ? 'win' : (finished ? 'loss' : 'open');
  return v>line ? 'loss' : (finished ? 'win' : 'open');
}

function paintTickets(){
  for(const t of CFG.tickets||[]){
    const sec=document.querySelector('section[data-tid="'+t.id+'"]'); if(!sec) continue;
    const states=t.legs.map(l => (ST[l]||{state:'open'}).state);
    const wins=states.filter(x=>x==='win').length, lost=states.includes('loss');
    const cnt=sec.querySelector('.donecnt'); if(cnt) cnt.textContent=' · '+wins+'/'+t.legs.length+' noh vyšlo';
    const badge=sec.querySelector('.badge');
    if(badge){ if(lost){badge.className='badge loss';badge.textContent='NEVYŠLO';}
      else if(wins===t.legs.length){badge.className='badge win';badge.textContent='VYŠLO';} }
    const hint=sec.querySelector('.cashhint'); if(!hint) continue;
    const open=t.legs.filter(l => (ST[l]||{state:'open'}).state==='open');
    hint.textContent='';
    if(!lost && open.length===1){
      const leg=CFG.legs[open[0]]||{}; const m=MIN[leg.match]||{};
      const v=(ST[open[0]]||{}).v;
      if((m.minute||0)>=70) hint.textContent='💸 Chybí už jen poslední noha ('+(leg.match||'')+', '+m.minute+'. min'+(v!==null&&v!==undefined?', zatím '+v:'')+'). Jestli Betano nabízí cash-out, je teď dobrá chvíle ho zvážit.';
      else hint.textContent='⏳ Chybí už jen 1 noha.';
    }
  }
}

function paint(lid, leg, v, info){
  document.querySelectorAll('li[data-lid="'+lid+'"]').forEach(li => {
    if(li.classList.contains('win')||li.classList.contains('loss')) return;
    const bar=li.querySelector('.bar'), txt=li.querySelector('.bartxt'), lv=li.querySelector('.livetag');
    const line=parseFloat(leg.line||0.5), over=(leg.side||'over')==='over', target=Math.floor(line)+1;
    if(v!==null && over && v>=target){  // splněno: čára zmizí, fajfka
      if(bar) bar.remove();
      if(txt){ txt.textContent='✅ splněno ('+v+' / '+String(line).replace('.',',')+')'; txt.classList.add('donetag'); }
      const ic=li.querySelector('.ic'); if(ic) ic.textContent='✅';
    } else if(v!==null && bar){
      bar.querySelector('i').style.width=Math.min(100,100*v/target)+'%';
      bar.className='bar '+(over ? 'ok' : 'bad');  // více = zelená nahoru, méně = červená nahoru
      txt.textContent = v+' / '+String(line).replace('.',',')+(over?'':' (méně)');
      const ic=li.querySelector('.ic'); if(ic) ic.textContent = over ? (v>=target?'✅':'⏳') : (v>=target?'❌':'⏳');
      li.classList.toggle('lostlive', !over && v>=target);
    }
    if(lv) lv.textContent = info;
  });
}

const status = document.getElementById('livestatus');
async function tick(){
  const now=Date.now(); let running=0, ok=0;
  for(const [match, m] of Object.entries(CFG.matches)){
    const ko=Date.parse(m.kickoff); if(!(now>=ko-5*60e3 && now<=ko+135*60e3)) continue;
    running++;
    try{
      const r=await fetch(CFG.proxy.replace(/\/$/,'')+'/live/'+m.id, {cache:'no-store'});
      if(!r.ok) continue;
      const j=await r.json(); const d=j.data||j; ok++;
      const clock = d.clock ? (typeof d.clock==='object' ? (d.clock.minute||d.clock.display||'') : d.clock) : '';
      const finished = /finish|ended|ft|full/i.test(d.status||'') && !d.live;
      if(finished && !(d.stats||[]).length) continue;  // po konci API statistiky maže – necháme poslední stav na stránce
      const minute = parseInt(clock)||0; MIN[match]={minute, finished};
      const info = (finished?'⚪ konec ':'🔴 ')+(clock&&!finished? clock+"' ":'')+(d.score_home??'')+':'+(d.score_away??'');
      for(const [lid, leg] of Object.entries(CFG.legs)){ if(leg.match!==match || leg.result) continue;
        const v=legValue(d, leg); paint(lid, leg, v, info); ST[lid]={state: legState(leg, v, finished), v}; }
    }catch(e){ console.log('live', match, e); }
  }
  paintTickets();
  if(status) status.textContent = running ? ('🔴 Živě: '+ok+'/'+running+' zápasů, obnova každých 15 s · '+new Date().toLocaleTimeString('cs-CZ')) : 'Teď neběží žádný zápas z tiketů.';
}
tick(); setInterval(tick, 15000);
})();
"""
