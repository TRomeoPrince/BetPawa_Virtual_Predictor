/* Prediction Heartbeat: five newest SETTLED outcomes of one exact strategy.
 * One component for client cards, admin cards and Admin > Pattern Test.
 * The server decides every WIN/LOSS; this file only draws what it receives and
 * never infers, pads or invents an outcome. */
(function(){
 'use strict';
 var NS='http://www.w3.org/2000/svg';
 function el(tag,cls,text){var n=document.createElement(tag);if(cls)n.className=cls;if(text!=null)n.textContent=text;return n}
 function icon(win){
  var s=document.createElementNS(NS,'svg');s.setAttribute('viewBox','0 0 16 16');s.setAttribute('aria-hidden','true');
  var p=document.createElementNS(NS,'path');
  p.setAttribute('d',win?'M3.8 8.4l2.7 2.7 5.7-6':'M4.5 4.5l7 7M11.5 4.5l-7 7');
  p.setAttribute('fill','none');p.setAttribute('stroke','#fff');p.setAttribute('stroke-width','2.2');
  p.setAttribute('stroke-linecap','round');p.setAttribute('stroke-linejoin','round');
  s.appendChild(p);return s;
 }
 function describe(i){
  var parts=[i.fixture];
  if(i.matchday!=null)parts.push('MD '+i.matchday);
  if(i.score)parts.push(i.score);
  parts.push(i.result);
  return parts.join(' \u00b7 ');
 }
 function summaryLine(i){
  return describe(i)+(i.market?' \u00b7 '+i.market:'');
 }
 /* opts.admin: also offer the inspection table. opts.title: heading text. */
 function render(hb,opts){
  opts=opts||{};
  if(!hb)return null;
  var root=el('div','bpvHb'+(opts.compact?' compact':''));root.setAttribute('role','group');
  var title=(opts.title===false||opts.compact)?null:el('span','bpvHbTitle',opts.title||'Prediction Heartbeat');
  if(title)root.appendChild(title);
  var list=hb.indicators||[];
  var row=el('div','bpvHbRow');
  if(!list.length){
   root.classList.add('empty');
   row.appendChild(el('span','bpvHbEmpty',opts.compact?'No settled matches':'No settled matches yet'));
  }
  var live=el('div','bpvHbLive');live.setAttribute('aria-live','polite');
  /* The server sends newest first. Circles read left to right like writing:
     oldest on the left, most recent on the right. rank 0 = most recent. */
  list.slice().reverse().forEach(function(item,pos){
   var rank=list.length-1-pos;
   var win=item.result==='WIN';
   var b=el('button','bpvHbDot '+(win?'win':'loss'));
   b.type='button';
   b.setAttribute('aria-label',(rank===0?'Most recent: ':rank+' match'+(rank===1?'':'es')+' ago: ')+summaryLine(item));
   b.title=summaryLine(item);
   b.appendChild(icon(win));
   b.addEventListener('click',function(ev){
    ev.stopPropagation();
    var open=b.getAttribute('aria-expanded')==='true';
    row.querySelectorAll('.bpvHbDot').forEach(function(x){x.setAttribute('aria-expanded','false')});
    b.setAttribute('aria-expanded',open?'false':'true');
    live.textContent=open?'':summaryLine(item);
   });
   row.appendChild(b);
  });
  root.appendChild(row);
  root.appendChild(el('span','bpvHbCaption',opts.compact?(list.length?'Last '+list.length:'Last 5'):(list.length?'Last '+list.length+(list.length===1?' match':' matches'):'Last 5 matches')));
  root.appendChild(live);
  if(opts.admin&&list.length&&list[0].settlement)root.appendChild(table(list,{collapsed:true}));
  return root;
 }
 /* Inspection table: fixture, date/matchday, market, expected, actual, outcome, status. */
 function table(list,opts){
  opts=opts||{};
  var box=opts.collapsed?el('details','bpvHbDetails'):el('div','bpvHbDetails open');
  if(opts.collapsed)box.appendChild(el('summary',null,'Inspect last '+list.length));
  var wrap=el('div','bpvHbTableWrap');
  var t=el('table','bpvHbTable');
  var head=el('tr');
  ['Fixture','Date','Prediction','Actual result','Outcome','Status'].forEach(function(h){head.appendChild(el('th',null,h))});
  var thead=el('thead');thead.appendChild(head);t.appendChild(thead);
  var body=el('tbody');
  list.forEach(function(i){
   var tr=el('tr');
   tr.appendChild(el('td',null,i.fixture));
   /* Source data stores no per-match completion timestamp; the authoritative
      chronology is season + matchday, so that is what is shown. */
   tr.appendChild(el('td',null,(i.season!=null?'S'+i.season+' ':'')+'MD '+i.matchday));
   tr.appendChild(el('td',null,i.expected||i.market||'\u2014'));
   tr.appendChild(el('td',null,i.actual||i.score||'Score unavailable'));
   var o=el('td');o.appendChild(el('span','bpvHbBadge '+(i.result==='WIN'?'win':'loss'),i.result));
   tr.appendChild(o);
   tr.appendChild(el('td',null,i.status||'Settled'));
   body.appendChild(tr);
  });
  t.appendChild(body);wrap.appendChild(t);box.appendChild(wrap);
  return box;
 }
 window.BPVHeartbeat={render:render,table:table};
})();
