/* BPV live status — a single reusable, source-verified matchday component.
 * All seven member routes share this implementation and one backend endpoint.
 * No inferred kickoff windows, fabricated feed health or client-device "verified" time.
 */
(function(root){
 "use strict";
 if(root.BPVLiveStatus)return;
 const EAT="Africa/Kampala";
 const POLL_MS=30000;
 const MAX_FRESH_MS=75000;
 const clock=new Intl.DateTimeFormat("en-UG",{
  timeZone:EAT,hour:"numeric",minute:"2-digit",hour12:true
 });
 const fullClock=new Intl.DateTimeFormat("en-UG",{
  timeZone:EAT,day:"numeric",month:"short",hour:"numeric",minute:"2-digit",hour12:true
 });
 const node=(tag,className,value)=>{
  const el=document.createElement(tag);
  if(className)el.className=className;
  if(value!==undefined)el.textContent=String(value);
  return el;
 };
 const when=iso=>{
  const date=iso?new Date(iso):null;
  return date&&Number.isFinite(date.getTime())?date:null;
 };
 const formatWindow=round=>{
  const start=when(round?.round_open_utc),end=when(round?.round_close_utc);
  if(!start||!end||start>=end)return "Schedule unavailable";
  return clock.format(start)+" – "+clock.format(end)+" EAT";
 };
 const icon=()=>{
  const ns="http://www.w3.org/2000/svg";
  const svg=document.createElementNS(ns,"svg");
  svg.setAttribute("viewBox","0 0 24 24");
  svg.setAttribute("width","15");svg.setAttribute("height","15");
  svg.setAttribute("fill","none");svg.setAttribute("stroke","currentColor");
  svg.setAttribute("stroke-width","1.9");
  svg.setAttribute("stroke-linecap","round");
  svg.setAttribute("stroke-linejoin","round");
  svg.setAttribute("aria-hidden","true");
  for(const d of ["M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10Z","m9 12 2 2 4-4"]){
   const path=document.createElementNS(ns,"path");
   path.setAttribute("d",d);svg.append(path);
  }
  return svg;
 };
 function create(host){
  const bar=node("section","bpv-live-matchday");
  bar.setAttribute("aria-label","Live virtual matchday status");
  bar.setAttribute("data-state","connecting");
  const grid=node("div","bpv-live-grid");
  const items={};
  const createCell=(key,label,description)=>{
   const cell=node("div","bpv-live-cell bpv-live-"+key);
   cell.tabIndex=0;
   cell.setAttribute("role","group");
   cell.setAttribute("aria-label",label);
   cell.dataset.tooltip=description;
   const heading=node("span","bpv-live-label",label);
   const value=node("strong","bpv-live-value","—");
   const detail=node("span","bpv-live-detail","");
   cell.append(heading,value,detail);
   grid.append(cell);
   items[key]={cell,heading,value,detail};
  };
  createCell("feed","Official Feed","Connection and synchronization status of BPV's official virtual-season feed");
  createCell("season","Season","Season ID verified from the live provider catalog");
  createCell("playing","Playing Now","Active matchday and its source-scheduled EAT window, not a guaranteed individual kickoff");
  createCell("next","Up Next","Next confirmed matchday and its scheduled window in East Africa Time");
  createCell("verified","Last Verified","Timestamp of the last successful provider verification, in East Africa Time");
  const feedHeading=items.feed.heading;
  const dot=node("i","bpv-live-dot");
  dot.setAttribute("aria-hidden","true");
  feedHeading.prepend(dot);
  items.verified.value.prepend(icon());
  const progress=node("div","bpv-live-progress");
  progress.setAttribute("aria-hidden","true");
  const progressFill=node("div","bpv-live-progress-fill");
  progress.append(progressFill);
  bar.append(grid,progress);
  host.append(bar);
  let lastValid=null,connecting=false,lastFetchFailed=false;
  const listeners=new Set();
  const serializeRound=data=>data?[
    data.current_season,data.active_round?.round_id,
    data.next_round?.round_id].join(":"):"unavailable";
  function repaint(){
   const now=Date.now();
   const verified=when(lastValid?.verified_at_utc);
   const age=verified?now-verified.getTime():Infinity;
   const current=lastValid?.active_round;
   const begins=when(current?.round_open_utc),ends=when(current?.round_close_utc);
   const playing=begins&&ends&&ends>begins&&now>=begins.getTime()&&now<ends.getTime();
   let state="disconnected";
   if(lastValid&&age<=MAX_FRESH_MS&&!lastFetchFailed&&playing)state="live";
   else if(lastValid&&age<=MAX_FRESH_MS*2)state="delayed";
   if(connecting&&!lastValid)state="connecting";
   bar.dataset.state=state;
   items.feed.value.textContent={
    live:"Connected",delayed:"Sync delayed",disconnected:"Unavailable",connecting:"Connecting…"
   }[state];
   items.feed.detail.textContent=state==="live"?"Official season verified":
    state==="delayed"?"Awaiting synchronization":
    state==="disconnected"?"No verified live feed":"Checking source…";
   items.season.value.textContent=lastValid?.current_season||"—";
   items.season.detail.textContent=lastValid?"Official catalog":"Not verified";
   items.playing.value.textContent=lastValid?.current_matchday?
    "Matchday "+lastValid.current_matchday:"—";
   items.playing.detail.textContent=formatWindow(lastValid?.active_round);
   items.next.value.textContent=lastValid?.next_matchday?
    "Matchday "+lastValid.next_matchday:"—";
   items.next.detail.textContent=formatWindow(lastValid?.next_round);
   items.verified.value.replaceChildren(icon(),node("span","",verified?
    clock.format(verified)+" EAT":"—"));
   items.verified.detail.textContent=verified?
    (state==="live"?"Successful verification":"Last successful check"):"Not verified";
   items.feed.cell.dataset.tooltip=state==="live"?
    "Official provider catalog verified recently. Active matchday window confirmed.":
    state==="delayed"?"The last successful provider verification is becoming stale or its round window ended.":
    "No currently verified, up-to-date virtual season is available.";
   items.playing.cell.dataset.tooltip=playing?
    "Verified active round: "+formatWindow(current)+". Individual match kickoffs may differ.":
    "Current round awaiting synchronization. Previously confirmed source window: "+formatWindow(current);
   items.next.cell.dataset.tooltip="Verified upcoming round: "+formatWindow(lastValid?.next_round)+
    ". Times are East Africa Time (UTC+3).";
   items.verified.cell.dataset.tooltip=verified?
    "Last actual successful provider verification: "+fullClock.format(verified)+" EAT.":
    "No successful verification has been recorded on this page.";
   const ratio=playing?Math.max(0,Math.min(1,
    (now-begins.getTime())/(ends.getTime()-begins.getTime()))):0;
   progressFill.style.width=(ratio*100).toFixed(2)+"%";
   progress.title=playing?"Current matchday "+Math.round(ratio*100)+"% elapsed":
    "Waiting for verified current matchday";
  }
  async function refresh(){
   if(connecting)return lastValid;
   connecting=true;
   try{
    const response=await fetch("/api/virtual/season-status",{
     credentials:"same-origin",cache:"no-store",
     headers:{"Accept":"application/json"}
    });
    if(!response.ok)throw Error("Source unavailable");
    const next=await response.json();
    if(next.status!=="live"||!next.current_season||!next.active_round||
       !when(next.verified_at_utc)||!when(next.active_round.round_close_utc)){
      throw Error("Unverified round");
    }
    const previous=serializeRound(lastValid);
    lastValid=next;lastFetchFailed=false;
    if(serializeRound(next)!==previous){
      for(const listener of listeners)listener(next);
    }
   }catch(_){
    lastFetchFailed=true;
   }finally{
    connecting=false;
    repaint();
   }
   return lastFetchFailed?null:lastValid;
  }
  function subscribe(listener){
   listeners.add(listener);
   if(lastValid)listener(lastValid);
   return ()=>listeners.delete(listener);
  }
  repaint();
  refresh();
  const ticker=setInterval(repaint,1000);
  const poll=setInterval(()=>{
   if(document.visibilityState==="visible")refresh();
  },POLL_MS);
  const visibility=()=>{if(document.visibilityState==="visible")refresh();};
  document.addEventListener("visibilitychange",visibility);
  return Object.freeze({
   element:bar,refresh,subscribe,snapshot:()=>lastValid,
   destroy:()=>{
    clearInterval(ticker);clearInterval(poll);
    document.removeEventListener("visibilitychange",visibility);
    listeners.clear();
   }
  });
 }
 root.BPVLiveStatus=Object.freeze({create});
})(window);
