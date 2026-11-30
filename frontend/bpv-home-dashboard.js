/* Compact BPVirtual member home. Read-only overview using existing protected APIs.
   No live recommendations, fixtures, strategy triggers or private account forms here. */
(() => {
  "use strict";
  if (location.pathname !== "/client") return;
  const main=document.querySelector("main.main");
  if (!main) return;
  const el=(tag,klass,value)=>{
    const node=document.createElement(tag);
    if(klass)node.className=klass;
    if(value!==undefined)node.textContent=String(value);
    return node;
  };
  const go=(label,href,klass="bpv-home-textlink")=>{
    const anchor=el("a",klass,label);anchor.href=href;return anchor;
  };
  const number=v=>Number(v||0).toLocaleString("en-UG",{maximumFractionDigits:0});
  const home=el("section","bpv-home bpv-home-compact");
  home.id="bpv-home-dashboard";
  home.setAttribute("aria-label","BPVirtual account overview");
  const hero=el("section","bpv-home-hero");
  const intro=el("div","bpv-home-hero-copy");
  intro.append(el("div","bpv-home-kicker","MY BPVIRTUAL"),el("h1","","Welcome back"));
  intro.append(el("p","bpv-home-subtitle","Everything important about your account, in one place."));
  const heroLinks=el("div","bpv-home-actions");
  heroLinks.append(go("My Picks Hub","/client/picks","bpv-home-primary"),
                   go("VIP Predictions","/client#modelRecommendationsSection","bpv-home-secondary"));
  intro.append(heroLinks);
  const membership=el("div","bpv-home-subscription");
  membership.append(el("span","bpv-home-eyebrow","SUBSCRIPTION"));
  const tier=el("strong","bpv-home-plan","Checking plan…");
  const expiry=el("span","bpv-home-muted","Checking expiry…");
  membership.append(tier,expiry,go("View subscription","/client#subscriptionPlans"));
  hero.append(intro,membership);home.append(hero);

  const metrics=el("section","bpv-home-stats");
  metrics.setAttribute("aria-label","Account activity statistics");
  const values={};
  for(const [key,title,detail] of [
    ["rate","Graded hit rate","Saved-pick outcomes"],
    ["wins","Wins","Graded saved selections"],
    ["picks","My Picks","Saved across markets"],
    ["profit","Journal net P/L","Reported bets · UGX"]
  ]){
    const card=el("div","bpv-home-stat");
    const value=el("strong","bpv-home-stat-value","—");values[key]=value;
    card.append(el("span","bpv-home-stat-label",title),value,
      el("small","bpv-home-muted",detail));
    metrics.append(card);
  }
  home.append(metrics);

  const quick=el("section","bpv-home-section");
  quick.append(el("h2","","Quick access"));
  const shortcuts=el("div","bpv-home-shortcuts");
  for(const [symbol,label,url] of [
    ["↗","Overs","/client/overs"],["↘","Unders","/client/unders"],
    ["⇄","BTTS","/client/btts"],["1X2","1X2","/client/1x2"],
    ["▣","Picks Hub","/client/picks"],["♛","VIP","/client#modelRecommendationsSection"],
    ["◈","Wallet","/client#referrals"],["⚙","Profile & Security","/client#accountSecurity"]
  ]){
    const link=go(label,url,"bpv-home-shortcut");
    link.replaceChildren(el("span","bpv-home-shortcut-icon",symbol),el("span","",label));
    shortcuts.append(link);
  }
  quick.append(shortcuts);home.append(quick);

  const summaries=el("div","bpv-home-summary-row");
  function summaryCard(title,href,action){
    const card=el("section","bpv-home-panel bpv-home-mini");
    const head=el("div","bpv-home-panel-head");
    head.append(el("h2","",title),go(action,href));
    card.append(head);summaries.append(card);return card;
  }
  const vipCard=summaryCard("VIP · Current matchday","/client#modelRecommendationsSection","View VIP");
  const vipCount=el("strong","bpv-home-big-number","—");
  const vipMeta=el("p","bpv-home-muted","Checking available predictions…");
  vipCard.append(vipCount,vipMeta);
  const walletCard=summaryCard("Predictor Coins","/client#referrals","Open wallet");
  const coins=el("strong","bpv-home-big-number","—");
  walletCard.append(coins,el("p","bpv-home-muted","Available balance from your wallet"));
  const proofCard=summaryCard("Win Proof","/client#winProofSubmit","Open proofs");
  const proofCount=el("strong","bpv-home-big-number","—");
  const proofText=el("p","bpv-home-muted","Your approved submissions");
  proofCard.append(proofCount,proofText);
  home.append(summaries);

  // Preserve the existing calculator, but keep it collapsed on the home page.
  const calc=document.getElementById("dashboardRoiCalculator");
  const roi=el("details","bpv-home-roi");
  roi.id="bpv-home-roi";
  roi.append(el("summary","","ROI & stake calculator"));
  if(calc)roi.append(calc);
  home.append(roi);
  main.prepend(home);
  const back=el("div","bpv-home-detail-header");
  back.append(go("← Dashboard","/client"),el("h1","","My workspace"));
  main.insertBefore(back,home);
  const sectionNames={
    accountSecurity:"Profile & Security",
    subscriptionPlans:"Subscription",
    referrals:"Predictor Coins & Referrals",
    winProofSubmit:"Win Proof",
    modelRecommendationsSection:"VIP Predictions",
    premiumPicksSection:"Published VIP Picks",
    picksHub:"My Picks Hub",
    marketResearch:"Markets",
    dcResearchSection:"1X2 Research"
  };
  function activate(){
    const key=decodeURIComponent(location.hash.slice(1));
    if(key==="dashboardRoiCalculator"||key==="bpv-home-roi"){
      roi.open=true;
      document.body.classList.add("bpv-dashboard-home-mode");
      document.body.classList.remove("bpv-dashboard-detail-mode");
      requestAnimationFrame(()=>roi.scrollIntoView({block:"nearest"}));
      return;
    }
    const target=Object.prototype.hasOwnProperty.call(sectionNames,key)
      ?document.getElementById(key):null;
    const detail=Boolean(target);
    document.body.classList.toggle("bpv-dashboard-home-mode",!detail);
    document.body.classList.toggle("bpv-dashboard-detail-mode",detail);
    for(const child of main.children)child.classList.remove("bpv-active-detail");
    if(detail){
      let visible=target;
      while(visible.parentElement&&visible.parentElement!==main)visible=visible.parentElement;
      visible.classList.add("bpv-active-detail");
      back.querySelector("h1").textContent=sectionNames[key];
      back.classList.add("bpv-active-detail");
      requestAnimationFrame(()=>{
        if(!target.hidden)target.scrollIntoView({block:"start",behavior:"instant"});
        else window.scrollTo({top:0});
      });
    }
  }
  window.addEventListener("hashchange",activate);
  activate();

  const get=async path=>{
    const response=await fetch(path,{credentials:"same-origin",cache:"no-store"});
    if(!response.ok)throw Error(String(response.status));
    return response.json();
  };
  async function loadAccount(){
    try{
      const {account:a={}}=await get("/api/auth/me");
      const sub=a.subscription||{};
      const name=String(a.display_name||a.username||"Member");
      intro.querySelector("h1").textContent="Welcome back, "+name;
      const vip=a.role==="admin"||Boolean(sub.is_active);
      tier.textContent=a.role==="admin"?"Administrator":vip
        ?String(sub.plan_label||"VIP Active"):"Free access";
      const end=sub.expires_at?new Date(sub.expires_at):null;
      if(end&&!Number.isNaN(end.getTime())&&vip){
        const days=Math.max(0,Math.ceil((end-Date.now())/86400000));
        expiry.textContent=days+" day"+(days===1?"":"s")+" remaining";
      }else expiry.textContent=vip?"Your account has active access":"No active VIP subscription";
      if(a.role==="admin"){coins.textContent="—";walletCard.querySelector("p").textContent="Client wallet only";}
    }catch(_){tier.textContent="Plan unavailable";expiry.textContent="View subscription for details";}
  }
  async function loadPerformance(){
    try{
      const data=await get("/api/client/picks?category=all&scope=all&outcome=all&limit=1&offset=0");
      const s=data.summary||{};
      values.rate.textContent=s.win_rate==null?"—":(100*Number(s.win_rate)).toFixed(1)+"%";
      values.wins.textContent=s.wins==null?"—":number(s.wins);
      values.picks.textContent=s.total==null?"—":number(s.total);
    }catch(_){/* Leave numbers unavailable rather than inventing results. */}
    try{
      const data=await get("/api/client/bet-journal?category=all&outcome=all&limit=1&offset=0");
      const amount=data.summary?.net_ugx;
      values.profit.textContent=amount==null?"—":(Number(amount)<0?"−":"")+"UGX "+number(Math.abs(Number(amount)));
    }catch(_){}
  }
  // A unique prediction is one fixture + market in the verified prepared round.
  // Count only this EAT calendar day's still-open VIP predictions.
  const eatDate=date=>new Intl.DateTimeFormat("en-CA",{
    timeZone:"Africa/Kampala",year:"numeric",month:"2-digit",day:"2-digit"
  }).format(date);
  async function loadVipCount(){
    try{
      const data=await get("/api/recommended-picks");
      const close=data.next_round_close_utc?new Date(data.next_round_close_utc):null;
      const open=data.next_round_open_utc?new Date(data.next_round_open_utc):null;
      const now=new Date();
      const today=open&&Number.isFinite(open.getTime())&&eatDate(open)===eatDate(now);
      const active=close&&Number.isFinite(close.getTime())&&close>now;
      if(!today||!active){
        vipCount.textContent="0";
        vipMeta.textContent="No verified VIP predictions for today's open matchday";
        return;
      }
      const predictions=Array.isArray(data.predictions)?data.predictions:[];
      const unique=new Set(predictions.map(p=>[
        p.league,p.target_home,p.target_away,p.expected
      ].join("|")));
      vipCount.textContent=number(unique.size);
      vipMeta.textContent="Season "+String(data.season||"—")+" · MD "+String(data.next_matchday||"—")+
        " · "+(unique.size===1?"prediction":"predictions")+" available";
    }catch(error){
      vipCount.textContent="—";
      vipMeta.textContent=error.message==="403"
        ?"VIP access required · Open VIP to view eligibility"
        :"VIP availability temporarily unavailable";
    }
  }
  async function loadWallet(){
    try{
      const {account:a={}}=await get("/api/auth/me");
      if(a.role==="admin")return;
      const w=await get("/api/referrals/wallet");
      coins.textContent=number(w.available_coins)+" PC";
    }catch(_){coins.textContent="—";}
  }
  async function loadProofs(){
    try{
      const data=await get("/api/win-proofs/mine");
      const c=data.counts||{};
      proofCount.textContent=number(c.approved);
      proofText.textContent=number(c.pending)+" pending · "+number(c.total)+" submitted";
    }catch(_){proofCount.textContent="—";proofText.textContent="Submission summary unavailable";}
  }
  loadAccount();loadPerformance();loadVipCount();loadWallet();loadProofs();
  window.BPVCompactHome={version:"20261130-v2",refreshVipCount:loadVipCount};
})();
