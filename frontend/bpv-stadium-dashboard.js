/* Unified BPV client layout, built from existing account-scoped BPV APIs.
   Every theme uses the SAME navigation, saved picks, research and calculator.
   The theme picker only changes colors and decoration; access and data do
   not change. No simulated bets, confidence, odds or results. */
(() => {
  "use strict";
  const page = location.pathname;
  const supportedMarkets = new Set(["overs","unders","btts","1x2"]);
  const isMarket = /^\/client\/(overs|unders|btts|1x2)$/.test(page);
  if (page !== "/client" && page !== "/client/picks" && !isMarket) return;
  const main = document.querySelector("main");
  if (!main || document.getElementById("stadium-shell")) return;
  const isPicks = page === "/client/picks";
  const isDashboard = page === "/client";
  const el = (tag, className, text) => {
    const result = document.createElement(tag);
    if (className) result.className = className;
    if (text != null) result.textContent = String(text);
    return result;
  };
  const money = value => Math.round(value).toLocaleString("en-UG", {maximumFractionDigits:0});
  // Unified left navigation for every theme. Use real routes and native
  // anchors; the sidebar is not a decorative mockup or a second top toolbar.
  const shell = el("div","stadium-shell");
  shell.id = "stadium-shell";
  const sidebar = el("aside","bpv-sidebar");
  sidebar.id = "bpv-client-sidebar";
  sidebar.setAttribute("aria-label","BPV navigation sidebar");

  const brand = el("a","bpv-sidebar-brand");
  brand.href="/client";
  brand.append(el("span","bpv-sidebar-logo","BP"));
  const brandText=el("span","bpv-sidebar-brand-text","BetPawa ");
  brandText.append(el("b","","Predictor"));
  brand.append(brandText);

  const collapseSidebar=el("button","bpv-sidebar-collapse","❮");
  collapseSidebar.type="button";
  collapseSidebar.setAttribute("aria-controls","bpv-client-sidebar");
  collapseSidebar.setAttribute("aria-label","Minimize sidebar");
  collapseSidebar.title="Minimize sidebar";
  const closeSidebar=el("button","bpv-sidebar-close","✕");
  closeSidebar.type="button";
  closeSidebar.setAttribute("aria-label","Close navigation");
  closeSidebar.setAttribute("aria-controls","bpv-client-sidebar");

  const sideHeading=el("div","bpv-sidebar-heading");
  sideHeading.append(brand,collapseSidebar,closeSidebar);

  const tier=el("span","bpv-sidebar-tier","Checking access…");
  tier.setAttribute("aria-live","polite");
  const nav=el("nav","bpv-side-nav");
  nav.setAttribute("aria-label","BPV primary navigation");
  const navAnchors=new Map();
  // Consistent 20px outline icons instead of mixed-weight Unicode glyphs.
  // These local SVG paths avoid external icon fonts and render on all devices.
  const iconPaths=Object.freeze({
    dashboard:["M3 3h7v7H3z","M14 3h7v7h-7z","M14 14h7v7h-7z","M3 14h7v7H3z"],
    picks:["M19 21l-7-4-7 4V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"],
    overs:["m22 7-8.5 8.5-5-5L2 17","M16 7h6v6"],
    unders:["m22 17-8.5-8.5-5 5L2 7","M16 17h6v-6"],
    btts:["m8 3-4 4 4 4","M4 7h16","m16 21 4-4-4-4","M20 17H4"],
    wins:["M8 21h8","M12 17v4","M7 3h10v7a5 5 0 0 1-10 0V3Z","M7 5H4v3a4 4 0 0 0 4 4","M17 5h3v3a4 4 0 0 1-4 4"],
    proof:["M4 3h16a1 1 0 0 1 1 1v16a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1z","M8 8h.01","m3 17 5-5 4 4 3-3 6 6"],
    vip:["m2 8 5 4 5-7 5 7 5-4-2 11H4L2 8Z","M4 19h16"],
    admin:["M12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6Z","M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06-1.94 1.94-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.52V21h-2.74v-.05a1.65 1.65 0 0 0-1-1.52 1.65 1.65 0 0 0-1.82.33l-.06.06-1.94-1.94.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.52-1H5v-2.74h.05a1.65 1.65 0 0 0 1.52-1 1.65 1.65 0 0 0-.33-1.82l-.06-.06 1.94-1.94.06.06a1.65 1.65 0 0 0 1.82.33 1.65 1.65 0 0 0 1-1.52V5h2.74v.05a1.65 1.65 0 0 0 1 1.52 1.65 1.65 0 0 0 1.82-.33l.06-.06 1.94 1.94-.06.06a1.65 1.65 0 0 0-.33 1.82 1.65 1.65 0 0 0 1.52 1H20v2.74h-.05a1.65 1.65 0 0 0-1.52 1Z"],
    account:["M20 21a8 8 0 0 0-16 0","M12 13a4 4 0 1 0 0-8 4 4 0 0 0 0 8Z"],
    profile:["M20 21a8 8 0 0 0-16 0","M12 13a4 4 0 1 0 0-8 4 4 0 0 0 0 8Z"],
    palette:["M12 3a9 9 0 1 0 9 9c0-1.1-.9-2-2-2h-2a2 2 0 0 1-2-2V6a3 3 0 0 0-3-3Z","M7.5 11h.01","M9 7h.01","M15 7h.01","M17 12h.01"],
    logout:["M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4","M16 17l5-5-5-5","M21 12H9"]
  });
  function navIcon(name){
    const namespace="http://www.w3.org/2000/svg";
    const svg=document.createElementNS(namespace,"svg");
    svg.setAttribute("class","bpv-side-icon");
    svg.setAttribute("viewBox","0 0 24 24");
    svg.setAttribute("width","20");
    svg.setAttribute("height","20");
    svg.setAttribute("fill","none");
    svg.setAttribute("stroke","currentColor");
    svg.setAttribute("stroke-width","1.85");
    svg.setAttribute("stroke-linecap","round");
    svg.setAttribute("stroke-linejoin","round");
    svg.setAttribute("focusable","false");
    svg.setAttribute("aria-hidden","true");
    for(const d of iconPaths[name]||[]){
      const path=document.createElementNS(namespace,"path");
      path.setAttribute("d",d);
      svg.append(path);
    }
    return svg;
  }
  // Four top-level destinations. Individual markets remain one tap away
  // inside the Markets disclosure, avoiding eight crowded sidebar buttons.
  const menu=[
    ["dashboard","Dashboard","/client","dashboard"],
    ["proof","Win Proof","/client#winProofSubmit","proof"],
    ["vip","VIP","/client#modelRecommendationsSection","vip"]
  ];
  for(const [key,label,url,icon] of menu){
    const anchor=el("a","bpv-side-link");
    anchor.href=url;
    anchor.dataset.section=key;
    if(key==="vip")anchor.title="VIP predictions or subscription plans";
    const glyph=navIcon(icon);
    anchor.append(glyph,el("span","bpv-side-label",label));
    anchor.title=label;
    nav.append(anchor);
    navAnchors.set(key,anchor);
  }
  const marketGroup=el("details","bpv-market-nav");
  marketGroup.id="bpv-market-nav";
  const marketToggle=el("summary","bpv-side-link");
  marketToggle.append(navIcon("overs"),el("span","bpv-side-label","Markets"));
  marketGroup.append(marketToggle);
  const marketLinks=el("div","bpv-market-nav-links");
  for(const [key,label,icon] of [
    ["overs","Overs","overs"],["unders","Unders","unders"],
    ["btts","BTTS","btts"],["1x2","1X2","wins"]
  ]){
    const link=el("a","bpv-side-link");
    link.href="/client/"+key;
    link.dataset.section=key;
    link.append(navIcon(icon),el("span","bpv-side-label",label));
    marketLinks.append(link);
    navAnchors.set(key,link);
  }
  marketGroup.append(marketLinks);
  nav.insertBefore(marketGroup,nav.children[1]);
  const adminConsole=el("a","bpv-side-link");
  adminConsole.href="/admin";
  adminConsole.hidden=true;
  adminConsole.append(
    navIcon("admin"),
    el("span","bpv-side-label","Admin console")
  );
  nav.append(adminConsole);

  // One account entry at the bottom: Sign Out is a deliberate account action,
  // never a primary navigation destination. <details> works with touch and keyboard.
  const accountMenu=el("details","bpv-account-menu");
  accountMenu.id="bpv-account-menu";
  const accountTrigger=el("summary","bpv-account-trigger");
  const accountAvatar=el("span","bpv-account-avatar");
  const accountInitial=el("span","bpv-account-initial","?");
  const accountVipDot=el("span","bpv-account-status-dot");
  accountVipDot.setAttribute("aria-hidden","true");
  accountAvatar.append(accountInitial,accountVipDot);
  accountTrigger.append(accountAvatar);
  const accountLabel=el("span","bpv-account-name","My Account");
  const accountMeta=el("small","bpv-account-meta","Account & settings");
  const accountCopy=el("span","bpv-account-copy");
  accountCopy.append(accountLabel,accountMeta);
  accountTrigger.append(accountCopy);
  accountTrigger.setAttribute("aria-label","My Account menu");
  accountTrigger.setAttribute("aria-controls","bpv-account-links");
  accountTrigger.setAttribute("aria-expanded","false");
  accountTrigger.title="My Account";
  const accountLinks=el("div","bpv-account-links bpv-floating-account");
  accountLinks.id="bpv-account-links";
  accountLinks.hidden=true;
  accountLinks.setAttribute("aria-label","Account options");
  function accountLink(label,href){
    const anchor=el("a","bpv-account-link");
    anchor.href=href;
    anchor.append(navIcon(label==="My subscription"?"vip":"profile"),el("span","",label));
    return anchor;
  }
  accountLinks.append(
    accountLink("Profile & security","/client#accountSecurity"),
    accountLink("My subscription","/client#subscriptionPlans")
  );
  // The Predictor Coins wallet is already ledger-backed. Link the member's
  // existing wallet; never manufacture a client balance for an admin account.
  const walletLink=accountLink("Predictor Coins Wallet","/client#referrals");
  walletLink.id="bpv-account-wallet";
  const walletAmount=el("small","bpv-account-wallet-balance","View balance");
  walletLink.append(walletAmount);
  accountLinks.append(walletLink);
  const appearance=el("button","bpv-account-link");
  appearance.append(navIcon("palette"),el("span","","Appearance & themes"));
  appearance.type="button";
  appearance.addEventListener("click",()=>{
    accountMenu.open=false;
    const picker=document.getElementById("bpv-theme-toggle");
    closeMenu();
    if(picker)picker.click();
    else location.assign("/client");
  });
  accountLinks.append(appearance);
  const logOut=el("button","bpv-account-link bpv-account-logout","Sign Out");
  logOut.replaceChildren(navIcon("logout"),el("span","","Sign Out"));
  logOut.type="button";
  accountLinks.append(logOut);
  // The options are portaled to <body> so the scrolling sidebar cannot clip
  // the bubble or its downward-pointing triangle on narrow screens.
  accountMenu.append(accountTrigger);
  document.body.append(accountLinks);
  function positionAccountPopover(){
    if(!accountMenu.open)return;
    const rect=accountTrigger.getBoundingClientRect();
    const margin=12,gap=14,viewportW=window.innerWidth,viewportH=window.innerHeight;
    const width=Math.min(Math.max(rect.width,196),viewportW-margin*2);
    const left=Math.min(Math.max(margin,rect.left),Math.max(margin,viewportW-width-margin));
    accountLinks.style.width=width+"px";
    accountLinks.style.left=left+"px";
    accountLinks.style.maxHeight=Math.max(100,viewportH-margin*2)+"px";
    const desiredHeight=accountLinks.scrollHeight;
    const spaceAbove=rect.top-gap-margin,spaceBelow=viewportH-rect.bottom-gap-margin;
    const placeAbove=spaceAbove>=desiredHeight || spaceAbove>=spaceBelow;
    const available=Math.max(96,placeAbove?spaceAbove:spaceBelow);
    const height=Math.min(desiredHeight,available);
    const top=placeAbove?rect.top-gap-height:rect.bottom+gap;
    accountLinks.style.maxHeight=height+"px";
    accountLinks.style.top=Math.max(margin,Math.min(top,viewportH-height-margin))+"px";
    accountLinks.dataset.placement=placeAbove?"top":"bottom";
    const center=rect.left+rect.width/2-left;
    accountLinks.style.setProperty("--bpv-arrow-left",Math.max(19,Math.min(width-19,center))+"px");
  }
  function syncAccountPopover(){
    if(!accountMenu.open){accountLinks.hidden=true;return;}
    accountLinks.hidden=false;
    requestAnimationFrame(positionAccountPopover);
  }
  accountLinks.addEventListener("click",event=>{
    if(event.target.closest("a")){accountMenu.open=false;closeMenu();}
  });
  // The account dropdown is portaled to <body>. Treat both its trigger
  // and its floating panel as one hover region, with time to cross the gap.
  let accountDropdownLeaveTimer=null;
  function cancelAccountDropdownLeave(){
    if(accountDropdownLeaveTimer!==null)clearTimeout(accountDropdownLeaveTimer);
    accountDropdownLeaveTimer=null;
  }
  function scheduleAccountDropdownLeave(event){
    if(!accountMenu.open||!["mouse","pen"].includes(event.pointerType))return;
    cancelAccountDropdownLeave();
    accountDropdownLeaveTimer=setTimeout(()=>{
      accountDropdownLeaveTimer=null;
      if(accountMenu.open&&!accountMenu.matches(":hover")&&!accountLinks.matches(":hover")){
        const focusInside=accountLinks.contains(document.activeElement);
        accountMenu.open=false;
        if(focusInside)accountTrigger.focus({preventScroll:true});
      }
    },380);
  }
  for(const region of [accountMenu,accountLinks]){
    region.addEventListener("pointerenter",cancelAccountDropdownLeave);
    region.addEventListener("pointerleave",scheduleAccountDropdownLeave);
  }
  accountMenu.addEventListener("toggle",()=>{
    if(!accountMenu.open)cancelAccountDropdownLeave();
    accountTrigger.setAttribute("aria-expanded",String(accountMenu.open));
    // The collapsed desktop rail opens before measuring the floating card.
    if(accountMenu.open&&collapsed){
      collapsed=false;
      try{localStorage.setItem(collapseKey,"no")}catch(_){}
      syncSidebar();
    }
    syncAccountPopover();
  });
  document.addEventListener("pointerdown",event=>{
    if(accountMenu.open&&!accountMenu.contains(event.target)&&!accountLinks.contains(event.target))
      accountMenu.open=false;
  });
  document.addEventListener("keydown",event=>{
    if(event.key==="Escape"&&accountMenu.open){
      event.preventDefault();
      accountMenu.open=false;
      accountTrigger.focus();
    }
  });
  window.addEventListener("resize",positionAccountPopover);
  window.addEventListener("scroll",positionAccountPopover,true);
  const navNotice=el("span","bpv-side-notice","");
  navNotice.setAttribute("role","status");
  navNotice.setAttribute("aria-live","polite");
  accountLinks.append(navNotice);
  const sideFooter=el("p","bpv-sidebar-footer",
    "25+ only · Independent virtual-football analysis. Betting can be psychologically harmful.");
  sidebar.append(sideHeading,tier,nav,accountMenu,sideFooter);
  // Desktop icon rail is a presentation choice, not a change to access,
  // navigation, session state or feature availability.
  const collapseKey="bpv-sidebar-collapsed-v1";
  let collapsed=false;
  try{collapsed=localStorage.getItem(collapseKey)==="yes"}catch(_){}
  function syncSidebar(){
    const compact=collapsed&&window.matchMedia("(min-width: 761px)").matches;
    shell.classList.toggle("bpv-collapsed",compact);
    collapseSidebar.textContent=compact?"❯":"❮";
    collapseSidebar.setAttribute("aria-label",compact?"Expand sidebar":"Minimize sidebar");
    collapseSidebar.setAttribute("aria-expanded",String(!compact));
    collapseSidebar.title=compact?"Expand sidebar":"Minimize sidebar";
  }
  collapseSidebar.addEventListener("click",()=>{
    collapsed=!collapsed;
    try{localStorage.setItem(collapseKey,collapsed?"yes":"no")}catch(_){}
    syncSidebar();
  });
  window.addEventListener("resize",syncSidebar);
  syncSidebar();

  // On phones, navigation is an accessible slide-in drawer instead of an
  // overflowing top bar. Desktop users see the full-height sticky sidebar.
  const mobileBar=el("div","bpv-mobile-bar");
  const menuToggle=el("button","bpv-menu-toggle","☰  Menu");
  menuToggle.type="button";
  menuToggle.setAttribute("aria-label","Open navigation");
  menuToggle.setAttribute("aria-controls","bpv-client-sidebar");
  menuToggle.setAttribute("aria-expanded","false");
  const mobileBrand=el("a","bpv-mobile-brand","BPV · Predictor");
  mobileBrand.href="/client";
  mobileBar.append(menuToggle,mobileBrand);
  const backdrop=el("button","bpv-sidebar-backdrop","");
  backdrop.type="button";
  backdrop.hidden=true;
  backdrop.setAttribute("aria-label","Close navigation overlay");
  function closeMenu(restoreFocus=false){
    const wasOpen=sidebar.classList.contains("bpv-sidebar-open");
    sidebar.classList.remove("bpv-sidebar-open");
    menuToggle.setAttribute("aria-expanded","false");
    backdrop.hidden=true;
    if(restoreFocus&&wasOpen)menuToggle.focus();
  }
  function openMenu(){
    sidebar.classList.add("bpv-sidebar-open");
    menuToggle.setAttribute("aria-expanded","true");
    backdrop.hidden=false;
    closeSidebar.focus();
  }
  menuToggle.addEventListener("click",()=>{
    if(sidebar.classList.contains("bpv-sidebar-open"))closeMenu(true);
    else openMenu();
  });
  closeSidebar.addEventListener("click",()=>closeMenu(true));
  backdrop.addEventListener("click",()=>closeMenu(true));
  document.addEventListener("keydown",event=>{
    if(event.key==="Escape"&&sidebar.classList.contains("bpv-sidebar-open")){
      event.preventDefault();
      closeMenu(true);
    }
  });
  nav.addEventListener("click",event=>{
    if(event.target.closest("a"))closeMenu();
  });

  logOut.addEventListener("click",async()=>{
    logOut.disabled=true;
    navNotice.textContent="Signing out…";
    try{
      const response=await fetch("/api/auth/logout",{
        method:"POST",credentials:"same-origin",cache:"no-store"
      });
      if(!response.ok)throw new Error("Sign out failed. Please try again.");
      location.assign("/login");
    }catch(error){
      logOut.disabled=false;
      navNotice.textContent=error.message;
    }
  });
  function navChoice(){
    if(isPicks)return "dashboard";
    if(isMarket)return page.split("/").pop();
    if(location.hash==="#winProofSubmit")return "proof";
    if(location.hash==="#premiumPicksSection"||location.hash==="#modelRecommendationsSection")return "vip";
    return "dashboard";
  }
  function syncNav(){
    const active=navChoice();
    marketGroup.open=isMarket;
    marketToggle.classList.toggle("is-active",isMarket);
    for(const [key,anchor] of navAnchors){
      const chosen=key===active;
      anchor.classList.toggle("is-active",chosen);
      if(chosen)anchor.setAttribute("aria-current",key==="proof"||key==="vip"?"location":"page");
      else anchor.removeAttribute("aria-current");
    }
  }
  syncNav();

  const overview = el("section","stadium-overview");
  overview.setAttribute("aria-label","My saved selections and performance");
  const heading = el("div","stadium-heading");
  const headingIcon = el("span","stadium-heading-icon","▥");
  headingIcon.setAttribute("aria-hidden","true");
  const headingCopy = el("div","");
  headingCopy.append(
    el("h2","","My Picks & Performance"),
    el("p","stadium-subtitle","Review your saved predictions, completed results and personal statistics. Choose a market from the navigation to explore the next matchday.")
  );
  heading.append(headingIcon,headingCopy);
  overview.append(heading);
  // One reusable, read-only component on ALL member routes. On Dashboard
  // and My Picks Hub it sits directly above the personal performance stats;
  // on market routes it appears at the top of the main content.
  const liveFeedHost=el("div","bpv-live-host");
  if(isMarket)main.prepend(liveFeedHost);
  else overview.append(liveFeedHost);
  const liveMatchday=window.BPVLiveStatus?.create(liveFeedHost) || null;

  const stats = el("div","stadium-stats");
  stats.setAttribute("aria-label","Your selection statistics");
  const statInfo = [
    ["stadium-win-rate","Graded hit rate","Only completed saved picks"],
    ["stadium-win-total","Graded wins","Saved selections, not bookmaker bets"],
    ["stadium-pick-total","Selected picks","Your private selection history"],
    ["stadium-journal-profit","Reported net P/L","UGX · self-reported bets only"]
  ];
  for (const [id,label,foot] of statInfo) {
    const card = el("div","stadium-stat");
    card.append(
      el("span","stadium-stat-label",label),
      Object.assign(el("b","stadium-stat-value","—"),{id}),
      el("small","stadium-stat-foot",foot)
    );
    stats.append(card);
  }
  overview.append(stats);
  // Pause decorative movement when hidden/offscreen; data loading is unaffected.
  const statCards=Array.from(stats.children);
  if("IntersectionObserver" in window){
    const observer=new IntersectionObserver(entries=>{
      for(const entry of entries)entry.target.classList.toggle("bpv-stat-visible",entry.isIntersecting);
    },{threshold:0.05});
    statCards.forEach(card=>observer.observe(card));
  }else statCards.forEach(card=>card.classList.add("bpv-stat-visible"));
  const syncStatVisibility=()=>stats.classList.toggle("bpv-stats-paused",document.hidden);
  document.addEventListener("visibilitychange",syncStatVisibility);
  syncStatVisibility();
  function updateStatValue(id,value){
    const node=document.getElementById(id);
    if(!node)return;
    const old=node.textContent;
    node.textContent=value;
    if(old!=="—"&&old!==value&&!window.matchMedia("(prefers-reduced-motion: reduce)").matches){
      const card=node.closest(".stadium-stat");
      if(card){
        card.classList.remove("bpv-stat-updated");
        void card.offsetWidth;
        card.classList.add("bpv-stat-updated");
        card.addEventListener("animationend",()=>card.classList.remove("bpv-stat-updated"),{once:true});
      }
    }
  }

  const tablePanel = el("section","stadium-table-section");
  const tableHead = el("div","stadium-panel-header");
  const tableHeadTitle = el("h2","","Current & Upcoming Saved Selections");
  const tableHeadLink = el("a","","All historical picks");
  tableHeadLink.href = "/client/picks";
  tableHeadLink.style.color = "#00f2a0";
  tableHeadLink.style.fontSize = "12px";
  tableHead.append(tableHeadTitle,tableHeadLink);
  const tableScroll = el("div","stadium-table-scroll");
  const table = el("table","stadium-table");
  table.setAttribute("aria-label","Your saved BPV selections");
  const thead = el("thead","");
  const hr = el("tr","");
  for (const col of ["Virtual matchup","Prediction market","Season / MD","Expected play (EAT)","Status"]){
    hr.append(el("th","",col));
  }
  thead.append(hr);
  const tbody = el("tbody","");
  tbody.id = "stadium-picks-rows";
  const initialRow = el("tr","");
  const initialCell = el("td","","Loading saved selections…");
  initialCell.colSpan = 5;
  initialRow.append(initialCell);
  tbody.append(initialRow);
  table.append(thead,tbody);
  tableScroll.append(table);
  const tableDisclaimer = el("p","stadium-disclaimer",
    "Selections are graded against match results. They are not verified wagers or bookmaker payouts.");
  tablePanel.append(tableHead,tableScroll,tableDisclaimer);
  overview.append(tablePanel);
  // Put personal identity and VIP membership before analytics on the dashboard.
  if (isDashboard) {
    const membership=main.querySelector(".membershipCard");
    if(membership)membership.insertAdjacentElement("afterend",overview);
    else main.prepend(overview);
  } else if(!isMarket) main.prepend(overview);
  // Keep the original My Picks Hub and all its real links/data, but place
  // it directly under the dashboard's performance overview.
  if(isDashboard){
    const myPicks=main.querySelector("#picksHub");
    if(myPicks)overview.insertAdjacentElement("afterend",myPicks);
  }
  main.classList.add("stadium-content");

  const rail = el("aside","stadium-rail");
  rail.setAttribute("aria-label","Suggested research");
  const recPanel = el("section","stadium-side-panel");
  recPanel.hidden=true; // No empty VIP recommendation panel or archived filler.
  const recHead = el("div","stadium-panel-header");
  const recTitle = el("div","");
  recTitle.append(
    el("h2","","Current-Round H2H Picks"),
    el("small","","Shown only when the actual season and upcoming round are verified")
  );
  recHead.append(recTitle);
  const recs = el("div","stadium-recs");
  recs.id="stadium-recommendations";
  recs.append(el("p","stadium-muted","Checking available model selections…"));
  const recActions = el("div","stadium-recs-actions");
  const copy = el("button","","Copy Picks");
  copy.type = "button";
  copy.disabled = true;
  const view = el("a","","View Markets");
  view.href = "/client/overs";
  recActions.append(copy,view);
  const recDis = el("p","stadium-disclaimer",
    "Current-round selections require an exact source schedule and venue/market match; copied picks never include archived watchlist entries.");
  recPanel.append(recHead,recs,recActions,recDis);
  rail.append(recPanel);

  const calcPanel = el("section","stadium-side-panel");
  const calcHead = el("div","stadium-panel-header");
  calcHead.append(el("h2","","ROI Calculator"));
  const calc = el("div","stadium-calc");
  const stakeLabel = el("label","","Your stake (UGX)");
  const stake = el("input","");
  stake.type="number";stake.id="stadium-calc-stake";stake.min="1";stake.step="1";
  stake.placeholder="Enter your stake";stake.inputMode="numeric";
  stakeLabel.append(stake);
  const oddsLabel = el("label","","Decimal odds (enter actual odds)");
  const odds = el("input","");
  odds.type="number";odds.id="stadium-calc-odds";odds.min="1.01";odds.max="1000";odds.step="0.01";
  odds.placeholder="Enter your odds";odds.inputMode="decimal";
  oddsLabel.append(odds);
  const calcResult = el("div","stadium-calc-result");
  const resultFields = [
    ["stadium-calc-return","Potential return"],
    ["stadium-calc-net","Net profit"],
    ["stadium-calc-roi","ROI"]
  ];
  for(const [id,label] of resultFields){
    const group=el("div","");
    group.append(el("small","",label),Object.assign(el("b","","—"),{id}));
    calcResult.append(group);
  }
  const calcNote = el("p","stadium-muted",
    "Illustrative return if the prediction wins. This does not predict the result.");
  calcNote.style.lineHeight="1.5";
  calcNote.style.margin="11px 0 0";
  calc.append(stakeLabel,oddsLabel,calcResult,calcNote);
  calcPanel.append(calcHead,calc);
  // Calculator lives in the dashboard content, not a persistent right rail.
  calcPanel.classList.add("bpv-dashboard-calculator");
  calcPanel.id="dashboardRoiCalculator";
  if(isDashboard){
    const hub=main.querySelector("#picksHub");
    if(hub)hub.insertAdjacentElement("afterend",calcPanel);
    else overview.insertAdjacentElement("afterend",calcPanel);
  }
  main.parentElement.insertBefore(shell,main);
  // No empty right column on dashboard or picks; all space goes to content.
  shell.classList.add("bpv-wide-content");
  if(isMarket)shell.classList.add("stadium-market-shell");
  shell.append(mobileBar,backdrop,sidebar,main);

  // On same-document hashes, scroll after layout creation; on a later page
  // navigation a delayed VIP section may become visible after API hydration.
  const scrollTargets = new Set(["winProofSubmit","modelRecommendationsSection","premiumPicksSection","subscriptionPlans","accountSecurity","marketResearch","picksHub","dashboardRoiCalculator"]);
  function jumpToSection(){
    syncNav();
    const targetName=location.hash.slice(1);
    if(!scrollTargets.has(targetName)) return;
    const target=document.getElementById(targetName);
    if(target && !target.hidden && getComputedStyle(target).display!=="none"){
      target.scrollIntoView({block:"start",behavior:"auto"});
    }
  }
  window.addEventListener("hashchange",()=>{closeMenu();jumpToSection();});
  if(location.hash) requestAnimationFrame(jumpToSection);

  function calculate(){
    const amount=Number(stake.value),decimal=Number(odds.value);
    const valid=stake.value.trim()!=="" && odds.value.trim()!=="" &&
      Number.isFinite(amount)&&Number.isFinite(decimal)&&amount>0&&decimal>=1.01&&decimal<=1000;
    document.getElementById("stadium-calc-return").textContent=valid?"UGX "+money(amount*decimal):"—";
    document.getElementById("stadium-calc-net").textContent=valid?"UGX "+money(amount*(decimal-1)):"—";
    document.getElementById("stadium-calc-roi").textContent=valid?((decimal-1)*100).toFixed(1)+"%":"—";
  }
  stake.addEventListener("input",calculate);
  odds.addEventListener("input",calculate);

  function showEmpty(message){
    tbody.replaceChildren();
    const tr=el("tr",""),td=el("td","",message);
    td.colSpan=5;td.className="stadium-empty";
    tr.append(td);tbody.append(tr);
  }
  function showPicks(items){
    tbody.replaceChildren();
    if(!items.length){
      showEmpty("No verified current or upcoming saved selections. Older results are kept in My Picks Hub.");
      return;
    }
    for(const item of items){
      const tr=el("tr","");
      const game=el("td","");
      const display=String(item.target_home||"")+" vs "+String(item.target_away||"");
      game.append(el("strong","",display),el("span","stadium-muted",item.league||"Virtual Football"));
      const selection=el("td","",item.expected||"—");
      const when=el("td","","Season "+String(item.season||"—")+" / "+String(item.matchday||"—"));
      const roundTime=window.BPVRoundTime?.savedPick(item)||
        {text:"Not available",label:"Expected play",note:"No schedule"};
      const whenPlays=el("td","stadium-round-time");
      whenPlays.title=roundTime.note;
      whenPlays.append(el("strong","",roundTime.text),
        el("span","stadium-muted",roundTime.label));
      const state=String(item.outcome||"PENDING").toUpperCase();
      const status=el("td","");
      status.append(el("span","stadium-status "+(state==="WON"?"won":state==="LOST"?"lost":"pending"),state));
      tr.append(game,selection,when,whenPlays,status);
      tbody.append(tr);
    }
  }
  async function getJSON(path){
    const response=await fetch(path,{credentials:"same-origin",cache:"no-store"});
    if(!response.ok) throw new Error(response.status===403?"Subscription or released access required":"Data currently unavailable");
    return response.json();
  }
  // The status bar is also the single page-level owner of verified feed
  // synchronization. Dashboard and H2H use the very same successful snapshot.
  // Market pages only need the status bar and never trigger the extra research
  // APIs until users press their market Check buttons.
  let seasonSnapshot=Promise.resolve(liveMatchday?.snapshot()||null);
  function validLiveRound(data,live){
    if(!live || live.status!=="live")return false;
    const next=data?.next_round_close_utc,open=data?.next_round_open_utc;
    if(!next || !open || !Number.isFinite(Date.parse(next)))return false;
    const current=String(data.season)===String(live.current_season);
    const nextSeason=String(data.season)===String(live.upcoming_season) &&
      Number(data.next_matchday)===1;
    const matchesCurrent=current &&
      Number(data.next_matchday)===Number(live.current_matchday) &&
      String(data.next_round_id)===String(live.active_round?.round_id);
    const matchesNext=(current || nextSeason) &&
      Number(data.next_matchday)===Number(live.next_matchday) &&
      String(data.next_round_id)===String(live.next_round?.round_id);
    return (matchesCurrent||matchesNext) &&
      Date.parse(next)>Date.now() && Date.parse(open)<=Date.parse(next);
  }
  async function loadAccount(){
    try{
      const data=await getJSON("/api/auth/me");
      const account=data.account||{};
      const admin=account.role==="admin";
      const vip=admin||!!account.subscription?.is_active;
      tier.textContent=admin?"ADMIN":vip?"VIP":"FREE";
      accountLabel.textContent=String(account.display_name||account.username||"My Account").slice(0,48);
      accountInitial.textContent=(accountLabel.textContent.trim().charAt(0)||"?").toUpperCase();
      accountMenu.dataset.access=vip?"vip":"free";
      accountMeta.textContent=admin?"Administrator":vip?"VIP member":"Free member";
      walletLink.hidden=admin;
      if(!admin){
        getJSON("/api/referrals/wallet").then(wallet=>{
          const amount=Number(wallet.available_coins);
          walletAmount.textContent=Number.isFinite(amount)
            ?amount.toLocaleString("en-US")+" PC available":"View balance";
        }).catch(()=>{walletAmount.textContent="View balance";});
      }
      tier.title=admin?"Administrator access":vip?"Your VIP subscription is active":"Free membership";
      adminConsole.hidden=!admin;
      const vipLink=navAnchors.get("vip");
      vipLink.href=vip?"/client#modelRecommendationsSection":"/purchase";
      vipLink.title=vip?"View available VIP predictions":"View VIP subscription plans";
      if(isDashboard && (location.hash==="#premiumPicksSection"||location.hash==="#modelRecommendationsSection")){
        if(!vip) location.replace("/purchase");
        else {
          const section=document.getElementById(location.hash.slice(1));
          if(section){
            const observer=new MutationObserver(()=>{
              if(!section.hidden){jumpToSection();observer.disconnect();}
            });
            observer.observe(section,{attributes:true,attributeFilter:["hidden"]});
            if(!section.hidden){jumpToSection();observer.disconnect();}
          }
        }
      }
    }catch(_){
      tier.textContent="Account unavailable";
      accountLabel.textContent="My Account";
      accountInitial.textContent="?";
      accountMenu.dataset.access="free";
      accountMeta.textContent="Account details unavailable";
    }
  }
  async function loadSaved(){
    try{
      const [data,live]=await Promise.all([
        getJSON("/api/client/picks?category=all&scope=all&outcome=all&limit=100&offset=0"),
        seasonSnapshot
      ]);
      const summary=data.summary||{};
      const rate=summary.win_rate;
      updateStatValue("stadium-win-rate",
        rate==null?"—":(Number(rate)*100).toFixed(1)+"%");
      updateStatValue("stadium-win-total",
        Number(summary.wins||0).toLocaleString("en-UG"));
      updateStatValue("stadium-pick-total",
        Number(summary.total||0).toLocaleString("en-UG"));
      // Never label unverified, expired, graded, or previous-season
      // selections as upcoming merely because the user saved them.
      const current=(data.items||[]).filter(item=>
        live && live.status==="live" &&
        String(item.season)===String(live.current_season) &&
        String(item.outcome||"PENDING").toUpperCase()==="PENDING" &&
        Number(item.matchday)>=Number(live.current_matchday) &&
        item.round_close_utc && Date.parse(item.round_close_utc)>Date.now());
      showPicks(current);
    }catch(error){showEmpty(error.message);}
  }
  async function loadJournal(){
    try{
      const data=await getJSON("/api/client/bet-journal?category=all&outcome=all&limit=1");
      const amount=Number(data.summary?.net_ugx||0);
      const field=document.getElementById("stadium-journal-profit");
      updateStatValue("stadium-journal-profit",
        (amount<0?"−":"")+"UGX "+money(Math.abs(amount)));
      field.classList.toggle("positive",amount>0);
      field.classList.toggle("negative",amount<0);
    }catch(_){/* leave placeholder, never invent data */}
  }
  let copyText="";
  async function loadRecommended(){
    try{
      const [data,live]=await Promise.all([
        getJSON("/api/recommended-picks"),seasonSnapshot
      ]);
      recPanel.hidden=true;
      recs.replaceChildren();
      copy.disabled=true;
      copyText="";
      const sourceVerified=validLiveRound(data,live);
      const predictions=sourceVerified?(data.featured_predictions||[]).filter(p=>
        p && p.expected && p.target_home && p.target_away):[];
      // No empty hero-sized panel: show only genuine, timely reviewed fixtures.
      recPanel.hidden=!sourceVerified||!predictions.length;
      if(recPanel.hidden)return;
      const rows=predictions.slice(0,6);
      const roundWindow=window.BPVRoundTime?.roundWindow(
        data.next_round_open_utc,data.next_round_close_utc);
      for(const item of rows){
        const card=el("div","stadium-rec");
        const evidence=item.research_evidence||{};
        const sample=Number.isFinite(evidence.validation_tests)?
          " · Historical "+evidence.validation_wins+"/"+evidence.validation_tests+
          " · Recent "+evidence.recent_wins+"/"+evidence.recent_tests:"";
        card.append(
          el("strong","",item.target_home+" vs "+item.target_away),
          el("span","stadium-rec-market",item.expected),
          el("small","","Source verified · Season "+data.season+
            " · MD "+data.next_matchday+
            (roundWindow?" · "+roundWindow.text:"")+
            sample)
        );
        recs.append(card);
      }
      copyText=rows.map(p=>p.target_home+" vs "+p.target_away+
        " — "+p.expected+" (Season "+data.season+", MD "+data.next_matchday+
        "; researched, not guaranteed)").join("\n");
      copy.disabled=false;
    }catch(error){
      recs.replaceChildren(el("p","stadium-empty",
        error.message==="Subscription or released access required"?
        "Current picks and this research catalog require eligible access.":
        "Current-round picks cannot be verified right now. Try again later."));
      recPanel.hidden=true;
      copy.disabled=true;
      copyText="";
    }
  }
  copy.addEventListener("click",async()=>{
    if(!copyText)return;
    try{
      await navigator.clipboard.writeText(copyText);
      copy.textContent="Copied";
    }catch(_){copy.textContent="Copy unavailable";}
  });

  /* The layout doesn't change authorization or grading. It only reads
     information already available to this signed-in BPV account. */
  loadAccount();
  if(!isMarket){
    loadSaved();
    loadJournal();
    loadRecommended();
  }
  liveMatchday?.subscribe(next=>{
    seasonSnapshot=Promise.resolve(next);
    // Expensive account-scoped data is refreshed only on a verified round
    // transition. An elapsed-progress tick never refetches these APIs.
    if(!isMarket){
      loadSaved();
      loadRecommended();
    }
  });
})();
