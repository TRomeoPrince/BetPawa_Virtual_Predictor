/* Admin overview uses existing authenticated administration responses only. */
(()=>{
 "use strict";
 const host=document.getElementById("bpvAdminHome");
 if(!host)return;
 const E=(tag,cls,txt)=>{
   const n=document.createElement(tag);if(cls)n.className=cls;
   if(txt!==undefined)n.textContent=String(txt);return n;
 };
 const go=(label,target,kind)=>{
   const btn=E("button",kind||"bpv-admin-shortcut",label);
   btn.type="button";btn.addEventListener("click",()=>window.BPVAdminShowTab?.(target));return btn;
 };
 const hero=E("section","bpv-admin-hero");
 const welcome=E("div","");
 welcome.append(E("div","bpv-admin-eyebrow","BPV · ADMINISTRATION"),E("h2","","Your operations overview"),
  E("p","","Review the important queues first. All management tools remain available under their sections."));
 hero.append(welcome,go("Review requests","purchases","bpv-admin-hero-action"));
 host.append(hero);
 const cards=E("div","bpv-admin-kpis"),v={};
 for(const [key,label] of [
  ["clients","Registered clients"],["vip","Active VIP members"],
  ["purchases","Pending payments"],["proofs","Win Proof reviews"],
  ["partners","Partner submissions"],["requests","Membership requests"]
 ]){
  const tile=E("article","bpv-admin-kpi");
  const count=E("strong","","—");v[key]=count;
  tile.append(E("span","",label),count);cards.append(tile);
 }
 host.append(cards);
 const shortcuts=E("section","bpv-admin-block");
 shortcuts.append(E("h3","","Quick actions"));
 const grid=E("div","bpv-admin-shortcuts");
 for(const [label,tab] of [
   ["Clients","clients"],["Payments","purchases"],["Win Proof","win-proofs"],
   ["Pattern Test","pattern-test"],["VIP Picks","premium-picks"],
   ["Free Access","free-releases"],["Referral Wallets","referral-wallets"],
   ["Pattern Partners","pattern-partners"],["Promotions","promotions"],
   ["Requests","requests"],["Strategies","strategies"],["Security","security"]
 ])grid.append(go(label,tab));
 shortcuts.append(grid);host.append(shortcuts);
 const queues=E("section","bpv-admin-block");
 queues.append(E("h3","","Needs your attention"));
 const list=E("div","bpv-admin-queue");
 const pendingRows={};
 for(const [key,label,tab] of [
   ["purchases","Payment verification","purchases"],
   ["proofs","Submitted screenshots","win-proofs"],
   ["partners","Pattern Partner reviews","pattern-partners"],
   ["requests","Membership requests","requests"]
 ]){
  const row=E("div","bpv-admin-queue-row");
  const copy=E("div","");
  copy.append(E("strong","",label));
  const meta=E("small","","Loading…");pendingRows[key]=meta;
  copy.append(meta);
  row.append(copy,go("Open queue",tab,"bpv-admin-queue-action"));list.append(row);
 }
 queues.append(list);host.append(queues);
 const foot=E("p","bpv-admin-note",
  "Counts are from existing admin data and pending review summaries. A pending status does not constitute a verified payment or winning bet.");
 host.append(foot);
 const counts=a=>Array.isArray(a)?a.length:0;
 const pending=a=>Array.isArray(a)?a.filter(x=>String(x.status||"").toLowerCase()==="pending").length:0;
 async function refreshProofCount(){
  try{
   const r=await fetch("/api/admin/win-proofs?status=pending&page=1&per_page=1",{
    credentials:"same-origin",cache:"no-store"
   });
   if(!r.ok)return;
   const data=await r.json();
   const count=data.counts?.pending ?? data.total ?? null;
   if(count!==null&&Number.isFinite(Number(count))){
    v.proofs.textContent=Number(count).toLocaleString("en-UG");
    pendingRows.proofs.textContent=count+" awaiting review";
   }
  }catch(_){}
 }
 function render(state){
  if(!state)return;
  const a=state.analytics||{};
  const c={
   clients:a.signups_total??counts(state.clients),
   vip:a.active_vip??null,
   purchases:pending(state.purchases),
   partners:pending(state.partnerSubmissions),
   requests:pending(state.requests)
  };
  for(const [key,value] of Object.entries(c)){
   if(v[key])v[key].textContent=value==null?"—":Number(value).toLocaleString("en-UG");
   if(pendingRows[key])pendingRows[key].textContent=
    value==null?"Data unavailable":value+" pending";
  }
  refreshProofCount();
 }
 window.BPVAdminHome={render};
 window.BPVAdminShowTab=tab=>{
  if(typeof showTab==="function")showTab(tab);
  const clicked=document.querySelector('[data-tab="'+tab+'"]');
  const group=clicked?.closest("details");
  if(group&&!window.matchMedia('(max-width:760px)').matches)group.open=true;
 };
})();
