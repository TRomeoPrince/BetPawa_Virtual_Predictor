/* BPV client overview. This is a presentation layer over existing account-scoped APIs.
   No mock wallet balances, fabricated fixtures, or extra authorization shortcuts. */
(() => {
  "use strict";
  if (location.pathname !== "/client") return;
  const main=document.querySelector("main.main");
  if(!main) return;
  const E=(tag,cls,txt)=>{
    const node=document.createElement(tag);
    if(cls)node.className=cls;
    if(txt!==undefined)node.textContent=String(txt);
    return node;
  };
  const link=(label,url,cls="")=>{
    const a=E("a",cls,label);a.href=url;return a;
  };
  const format=n=>Number(n||0).toLocaleString("en-UG",{maximumFractionDigits:0});
  const fallback=(v)=>v==null?"—":String(v);
  const home=E("section","bpv-home");
  home.id="bpv-home-dashboard";
  home.setAttribute("aria-label","My BPVirtual dashboard overview");
  const hero=E("section","bpv-home-hero");
  const intro=E("div","bpv-home-hero-copy");
  intro.append(E("p","bpv-home-kicker","MY BPVIRTUAL ACCOUNT"),E("h1","","Welcome to BPVirtual"));
  const heroDesc=E("p","bpv-home-subtitle","Your subscription, saved selections and account activity at a glance.");
  intro.append(heroDesc);
  const heroActions=E("div","bpv-home-actions");
  heroActions.append(link("Explore markets","/client/overs","bpv-home-primary"),link("My Picks Hub","/client/picks","bpv-home-secondary"));
  intro.append(heroActions);hero.append(intro);
  const subscription=E("section","bpv-home-subscription");
  subscription.append(E("span","bpv-home-eyebrow","YOUR MEMBERSHIP"));
  const plan=E("strong","bpv-home-plan","Loading account…");
  const expires=E("span","bpv-home-muted","Checking subscription");
  subscription.append(plan,expires,link("Manage plan","/client#subscriptionPlans","bpv-home-textlink"));
  hero.append(subscription);home.append(hero);

  const stats=E("section","bpv-home-stats");
  stats.setAttribute("aria-label","Personal performance statistics");
  const values=new Map();
  for(const [key,label,foot] of [
    ["rate","Graded hit rate","Completed saved selections only"],
    ["wins","Graded wins","Not verified bookmaker payouts"],
    ["total","Saved picks","Your private selection history"],
    ["profit","Reported net P/L","Manually entered bet journal"]
  ]){
    const tile=E("div","bpv-home-stat");
    tile.append(E("span","bpv-home-stat-label",label));
    const val=E("strong","bpv-home-stat-value","—");values.set(key,val);tile.append(val);
    tile.append(E("small","bpv-home-muted",foot));stats.append(tile);
  }
  home.append(stats);

  const shortcuts=E("section","bpv-home-section");
  shortcuts.append(E("h2","","Quick access"));
  const shortGrid=E("div","bpv-home-shortcuts");
  for(const [icon,label,url] of [
    ["↗","Overs","/client/overs"],["↘","Unders","/client/unders"],
    ["⇄","BTTS","/client/btts"],["1X2","1X2","/client/1x2"],
    ["▣","Picks Hub","/client/picks"],["♛","VIP picks","/client#modelRecommendationsSection"],
    ["▦","My Combo","/client/picks"],["▧","Bet Journal","/client/picks"],
    ["▤","Win Proof","/client#winProofSubmit"],["◈","Wallet","/client#referrals"],
    ["☷","Referrals","/client#referrals"],["⚙","My Account","/client#accountSecurity"]
  ]){
    const a=link(" ",url,"bpv-home-shortcut");a.replaceChildren();
    a.append(E("span","bpv-home-shortcut-icon",icon),E("span","",label));
    shortGrid.append(a);
  }
  shortcuts.append(shortGrid);home.append(shortcuts);

  const columns=E("div","bpv-home-columns");
  const left=E("div","bpv-home-column"),right=E("div","bpv-home-column");
  const picks=E("section","bpv-home-panel");
  const picksHead=E("div","bpv-home-panel-head");
  picksHead.append(E("h2","","Current market picks"),link("Open full picks","/client#modelRecommendationsSection","bpv-home-textlink"));
  picks.append(picksHead);
  const filter=E("div","bpv-home-filters");
  filter.setAttribute("role","group");
  filter.setAttribute("aria-label","Filter current market picks");
  const picksBody=E("div","bpv-home-picks","Loading available selections…");
  let currentMarket="all",currentPicks=[];
  for(const [id,label] of [["all","All"],["overs","Overs"],["unders","Unders"],["btts","BTTS"],["1x2","1X2"]]){
    const btn=E("button","bpv-home-filter"+(id==="all"?" active":""),label);btn.type="button";
    btn.setAttribute("aria-pressed",String(id==="all"));
    btn.addEventListener("click",()=>{
      currentMarket=id;
      for(const item of filter.children){
        const selected=item===btn;item.classList.toggle("active",selected);
        item.setAttribute("aria-pressed",String(selected));
      }
      renderPicks();
    });
    filter.append(btn);
  }
  const category=label=>{
    const v=String(label||"").toUpperCase();
    if(v.includes("OVER"))return "overs";
    if(v.includes("UNDER"))return "unders";
    if(v.includes("BTTS"))return "btts";
    if(["1","X","2","1X","X2","12","HOME WIN","AWAY WIN"].includes(v))return "1x2";
    return null;
  };
  function renderPicks(){
    picksBody.replaceChildren();
    const pool=currentPicks.filter(p=>currentMarket==="all"||category(p.expected)===currentMarket);
    if(!pool.length){
      picksBody.append(E("p","bpv-home-empty","No accessible current-round selections for this filter. Open the market to check availability."));
      return;
    }
    for(const p of pool.slice(0,6)){
      const row=E("div","bpv-home-pick");
      const fixture=E("div","");
      fixture.append(E("strong","",String(p.target_home||"?")+" vs "+String(p.target_away||"?")));
      fixture.append(E("small","bpv-home-muted",String(p.league||"Virtual football")+" · "+String(p.expected||"")));
      const action=link("View", "/client/"+category(p.expected),"bpv-home-textlink");
      row.append(fixture,action);picksBody.append(row);
    }
    if(pool.length>6)picksBody.append(link("See all "+pool.length+" selections","/client#modelRecommendationsSection","bpv-home-textlink"));
  }
  picks.append(filter,picksBody);left.append(picks);

  const recent=E("section","bpv-home-panel");
  const recentHead=E("div","bpv-home-panel-head");
  recentHead.append(E("h2","","My saved selections"),link("Full history","/client/picks","bpv-home-textlink"));
  recent.append(recentHead);
  const recentBody=E("div","bpv-home-list","Loading your saved picks…");
  recent.append(recentBody);left.append(recent);

  const account=E("section","bpv-home-panel");
  const accountHead=E("div","bpv-home-panel-head");
  accountHead.append(E("h2","","My Account"),link("Manage","/client#accountSecurity","bpv-home-textlink"));
  account.append(accountHead);
  const accountRows=E("div","bpv-home-account-rows");
  const info={};
  for(const [key,label] of [["member","Member"],["plan","Plan"],["expiry","Subscription expiry"],["access","Access"]]){
    const row=E("div","bpv-home-account-row");const value=E("strong","","—");
    row.append(E("span","",label),value);accountRows.append(row);info[key]=value;
  }
  account.append(accountRows);right.append(account);

  const combo=E("section","bpv-home-panel bpv-home-combo");
  const comboHead=E("div","bpv-home-panel-head");
  comboHead.append(E("h2","","My Combo"),link("Manage combo","/client/picks","bpv-home-textlink"));
  combo.append(comboHead);
  const comboList=E("div","bpv-home-list","Loading saved selections…");
  combo.append(comboList);right.append(combo);

  const wallet=E("section","bpv-home-panel");
  const walletHead=E("div","bpv-home-panel-head");
  walletHead.append(E("h2","","Predictor Coins"),link("Wallet & referrals","/client#referrals","bpv-home-textlink"));
  wallet.append(walletHead);
  const coins=E("strong","bpv-home-wallet","—");
  wallet.append(coins,E("p","bpv-home-muted","Available coins backed by your actual account ledger."));
  right.append(wallet);

  const proofs=E("section","bpv-home-panel");
  const proofHead=E("div","bpv-home-panel-head");
  proofHead.append(E("h2","","Win Proof"),link("Submit or review","/client#winProofSubmit","bpv-home-textlink"));
  proofs.append(proofHead);
  const proofCounts=E("div","bpv-home-proof-totals","Loading your submissions…");
  proofs.append(proofCounts);right.append(proofs);

  const calculator=document.getElementById("dashboardRoiCalculator");
  if(calculator){calculator.classList.add("bpv-home-calculator");right.append(calculator);}
  columns.append(left,right);home.append(columns);
  main.prepend(home);

  const title=E("div","bpv-home-detail-header");
  title.append(link("← Dashboard","/client","bpv-home-textlink"),E("h1","","Account workspace"));
  main.insertBefore(title,home);

  const sectionNames={
    winProofSubmit:"Win Proof",
    premiumPicksSection:"Published picks",
    modelRecommendationsSection:"VIP market picks",
    subscriptionPlans:"Subscription",
    accountSecurity:"My Account · Security",
    referrals:"Predictor Coins & Referrals",
    marketResearch:"Explore markets",
    picksHub:"My Picks Hub",
    dashboardRoiCalculator:"ROI Calculator",
    dcResearchSection:"1X2 research"
  };
  function activate(){
    const hash=decodeURIComponent(location.hash.replace(/^#/,""));
    const target=Object.prototype.hasOwnProperty.call(sectionNames,hash)?document.getElementById(hash):null;
    const detail=Boolean(target&&hash!=="dashboardRoiCalculator");
    document.body.classList.toggle("bpv-dashboard-home-mode",!detail);
    document.body.classList.toggle("bpv-dashboard-detail-mode",detail);
    for(const child of main.children)child.classList.remove("bpv-active-detail");
    if(detail){
      let visible=target;
      while(visible.parentElement&&visible.parentElement!==main)visible=visible.parentElement;
      visible.classList.add("bpv-active-detail");
      title.querySelector("h1").textContent=sectionNames[hash];
      title.classList.add("bpv-active-detail");
      requestAnimationFrame(()=>target.scrollIntoView({block:"start"}));
    }
  }
  window.addEventListener("hashchange",activate);
  activate();

  const json=async url=>{
    const response=await fetch(url,{credentials:"same-origin",cache:"no-store"});
    if(!response.ok)throw Error("Unavailable");
    return response.json();
  };
  async function loadAccount(){
    try{
      const data=await json("/api/auth/me"),a=data.account||{},sub=a.subscription||{};
      const name=String(a.display_name||a.username||"Member");
      intro.querySelector("h1").textContent="Welcome back, "+name;
      const active=Boolean(sub.is_active)||a.role==="admin";
      const tier=a.role==="admin"?"Administrator":active?String(sub.plan_label||sub.plan_code||"VIP Member"):"Free member";
      plan.textContent=tier;info.member.textContent=name;info.plan.textContent=tier;
      info.access.textContent=active?"Active":"Free access";
      const expiry=sub.expires_at?new Date(sub.expires_at):null;
      if(expiry&&!Number.isNaN(expiry.getTime())){
        const days=Math.max(0,Math.ceil((expiry.getTime()-Date.now())/86400000));
        expires.textContent="Expires "+expiry.toLocaleDateString("en-UG")+" · "+days+" day"+(days===1?"":"s")+" remaining";
        info.expiry.textContent=expiry.toLocaleDateString("en-UG");
      }else{
        expires.textContent=active?"Check subscription details":"Upgrade when you need VIP access";
        info.expiry.textContent=active?"Not specified":"No active VIP plan";
      }
      if(a.role==="admin"){wallet.querySelector("p").textContent="Client wallet balances are available only on client accounts.";coins.textContent="Not applicable";}
    }catch(_){plan.textContent="Account unavailable";expires.textContent="Open My Account to retry";}
  }
  async function loadSaved(){
    try{
      const data=await json("/api/client/picks?category=all&scope=all&outcome=all&limit=100&offset=0");
      const summary=data.summary||{};
      values.get("rate").textContent=summary.win_rate==null?"—":(Number(summary.win_rate)*100).toFixed(1)+"%";
      values.get("wins").textContent=summary.wins==null?"—":format(summary.wins);
      values.get("total").textContent=summary.total==null?"—":format(summary.total);
      recentBody.replaceChildren();
      const items=Array.isArray(data.items)?data.items:[];
      comboList.replaceChildren();
      const selected=items.filter(p=>String(p.outcome||"PENDING").toUpperCase()==="PENDING").slice(0,4);
      if(!selected.length){
        comboList.append(E("p","bpv-home-empty","No pending saved selections. Open My Picks Hub to build a combo."));
      }else{
        for(const pick of selected){
          const row=E("div","bpv-home-pick");
          const desc=E("div","");
          desc.append(E("strong","",String(pick.target_home||"?")+" vs "+String(pick.target_away||"?")));
          desc.append(E("small","bpv-home-muted",String(pick.expected||"") +" · MD "+String(pick.matchday||"—")));
          row.append(desc,link("Manage","/client/picks","bpv-home-textlink"));comboList.append(row);
        }
      }
      if(!items.length){recentBody.append(E("p","bpv-home-empty","No saved picks yet."));return;}
      for(const p of items.slice(0,5)){
        const row=E("div","bpv-home-pick");const desc=E("div","");
        desc.append(E("strong","",String(p.target_home||"?")+" vs "+String(p.target_away||"?")));
        desc.append(E("small","bpv-home-muted",String(p.expected||"")+" · MD "+String(p.matchday||"—")));
        row.append(desc,E("span","bpv-home-outcome",String(p.outcome||"Pending")));recentBody.append(row);
      }
    }catch(_){recentBody.textContent="Saved picks are unavailable right now.";}
  }
  async function loadJournal(){
    try{
      const data=await json("/api/client/bet-journal?category=all&outcome=all&limit=1");
      const net=data.summary?.net_ugx;
      values.get("profit").textContent=net==null?"—":(Number(net)<0?"−":"")+"UGX "+format(Math.abs(Number(net)));
    }catch(_){values.get("profit").textContent="—";}
  }
  async function loadWallet(){
    try{
      const a=(await json("/api/auth/me")).account||{};
      if(a.role==="admin")return;
      const data=await json("/api/referrals/wallet");
      coins.textContent=Number(data.available_coins||0).toLocaleString("en-UG")+" PC";
    }catch(_){coins.textContent="Not available";}
  }
  async function loadProofs(){
    try{
      const data=await json("/api/win-proofs/mine");
      const c=data.counts||{};proofCounts.replaceChildren();
      for(const [label,key] of [["Approved","approved"],["Pending","pending"],["Rejected","rejected"]]){
        const tile=E("div","bpv-home-proof-count");
        tile.append(E("strong","",fallback(c[key])),E("span","",label));proofCounts.append(tile);
      }
    }catch(_){proofCounts.textContent="Submission counts unavailable.";}
  }
  async function loadCurrent(){
    try{
      const data=await json("/api/recommended-picks");
      // Do not turn unqualified research candidates into dashboard picks.
      currentPicks=(Array.isArray(data.featured_predictions)?data.featured_predictions:[])
        .filter(p=>p&&category(p.expected)&&p.target_home&&p.target_away);
      renderPicks();
    }catch(_){currentPicks=[];renderPicks();}
  }
  loadAccount();loadSaved();loadJournal();loadWallet();loadProofs();loadCurrent();
})();
