/* BPV shared themes · privacy-first, no account or server storage. */
(function () {
  "use strict";
  var STORAGE_KEY = "bpv-theme-choice-v1";
  var OPTIONS = [
    {id:"system", name:"Follow Device", detail:"Light or dark automatically", sample:"system"},
    {id:"light", name:"Botanical Light", detail:"Clean, natural and bright", sample:"light"},
    {id:"dark", name:"Midnight", detail:"Deep, calm and focused", sample:"dark"},
    {id:"stadium", name:"Stadium Neon", detail:"Floodlights, emerald glow and VIP gold", sample:"stadium"},
    {id:"forest", name:"Forest", detail:"Fresh leaves and pine", sample:"forest"},
    {id:"ocean", name:"Ocean", detail:"Clear blue and sea glass", sample:"ocean"},
    {id:"sunset", name:"Sunset", detail:"Warm peach and terracotta", sample:"sunset"},
    {id:"violet", name:"Royal Violet", detail:"Lavender and amethyst", sample:"violet"}
  ];
  var COLORS = {
    light:"#f6f9f1",dark:"#111d20",stadium:"#061016",forest:"#edf5e9",
    ocean:"#eaf5fa",sunset:"#fff3e9",violet:"#f4f0fc"
  };
  function valid(id) {return OPTIONS.some(function(item){return item.id === id;});}
  function read() {
    try { var value = localStorage.getItem(STORAGE_KEY); return valid(value)?value:"system"; }
    catch (_) { return "system"; }
  }
  function save(value) {
    try {localStorage.setItem(STORAGE_KEY,value);} catch (_) { /* storage disabled */ }
  }
  var mq;
  try {mq = window.matchMedia ? window.matchMedia("(prefers-color-scheme: dark)") : null;}
  catch (_) {mq = null;}
  var selected = read();
  var current = "light";
  var page = window.location.pathname;
  var pageName = page === "/" ? "index" : page.indexOf("/client/") === 0 ?
    (page === "/client/picks" ? "picks" : "market") :
    (page === "/access" ? "access-link" : page.substring(1).split("/")[0] || "index");
  document.documentElement.setAttribute("data-bpv-page",pageName);
  function resolved(name) { return name === "system" ? (mq && mq.matches ? "dark" : "light") : name; }
  function syncMenu() {
    var root = document.getElementById("bpv-theme-root");
    if(!root) return;
    var label = root.querySelector(".bpv-theme-current");
    if(label) label.textContent = OPTIONS.filter(function(x){return x.id===selected;})[0].name;
    root.querySelectorAll("[data-bpv-pick]").forEach(function(button) {
      var chosen = button.getAttribute("data-bpv-pick") === selected;
      button.setAttribute("aria-pressed", String(chosen));
      button.classList.toggle("bpv-is-selected",chosen);
    });
  }
  function setTheme(name,persist) {
    if(!valid(name)) return false;
    selected = name;
    current = resolved(name);
    document.documentElement.setAttribute("data-bpv-theme",current);
    document.documentElement.setAttribute("data-bpv-choice",selected);
    document.documentElement.style.colorScheme = (current === "dark" || current === "stadium") ? "dark" : "light";
    var themeMeta = document.querySelector('meta[name="theme-color"]');
    if(themeMeta) themeMeta.setAttribute("content", COLORS[current]);
    if(persist) save(selected);
    syncMenu();
    return true;
  }
  setTheme(selected,false); // Apply before page CSS and body are parsed.
  if(mq) {
    var onSystemChange = function() {if(selected === "system") setTheme("system",false);};
    if(mq.addEventListener) mq.addEventListener("change",onSystemChange);
    else if(mq.addListener) mq.addListener(onSystemChange);
  }
  function makePicker() {
    if(document.getElementById("bpv-theme-root") || !document.body) return;
    var root = document.createElement("div");
    root.id = "bpv-theme-root";
    var toggle = document.createElement("button");
    toggle.id = "bpv-theme-toggle";
    toggle.type = "button";
    toggle.setAttribute("aria-haspopup","true");
    toggle.setAttribute("aria-expanded","false");
    toggle.setAttribute("aria-controls","bpv-theme-menu");
    toggle.setAttribute("aria-label","Choose color theme");
    var icon = document.createElement("span");
    icon.className = "bpv-theme-icon";
    icon.setAttribute("aria-hidden","true");
    icon.textContent = "◐";
    var short = document.createElement("span");
    short.textContent = "Themes";
    toggle.append(icon,short);
    var panel = document.createElement("section");
    panel.id = "bpv-theme-menu";
    panel.setAttribute("aria-label","Appearance settings");
    panel.hidden = true;
    var heading = document.createElement("div");
    heading.className = "bpv-theme-heading";
    var title = document.createElement("strong");
    title.textContent = "Make BPV yours";
    var subtitle = document.createElement("span");
    subtitle.className = "bpv-theme-current";
    heading.append(title,subtitle);
    panel.append(heading);
    var list = document.createElement("div");
    list.className = "bpv-theme-options";
    for(var i=0;i<OPTIONS.length;i++){
      (function(opt){
        var button = document.createElement("button");
        button.type = "button";
        button.className = "bpv-theme-option";
        button.setAttribute("data-bpv-pick",opt.id);
        button.setAttribute("aria-pressed","false");
        var swatch = document.createElement("span");
        swatch.className = "bpv-theme-swatch";
        swatch.setAttribute("data-bpv-swatch",opt.sample);
        swatch.setAttribute("aria-hidden","true");
        var copy = document.createElement("span");
        copy.className = "bpv-theme-option-text";
        var name = document.createElement("strong");
        name.textContent = opt.name;
        var description = document.createElement("small");
        description.textContent = opt.detail;
        copy.append(name,description);
        var check = document.createElement("span");
        check.className = "bpv-theme-selected-mark";
        check.textContent = "✓";
        check.setAttribute("aria-hidden","true");
        button.append(swatch,copy,check);
        button.addEventListener("click",function(){
          setTheme(opt.id,true);
          close();
          toggle.focus();
        });
        list.append(button);
      })(OPTIONS[i]);
    }
    panel.append(list);
    root.append(panel,toggle);
    document.body.append(root);
    function close(){
      panel.hidden = true;
      toggle.setAttribute("aria-expanded","false");
    }
    function open(){
      panel.hidden = false;
      toggle.setAttribute("aria-expanded","true");
      var active = panel.querySelector('[aria-pressed="true"]');
      if(active) active.focus();
    }
    toggle.addEventListener("click",function(){
      if(panel.hidden) open(); else close();
    });
    // Theme selection is a real dropdown: mouse/pen leaving the picker
    // dismisses it after a brief grace period. Touch never auto-dismisses.
    var themeLeaveTimer = null;
    root.addEventListener("pointerenter",function(){
      if(themeLeaveTimer !== null) clearTimeout(themeLeaveTimer);
      themeLeaveTimer = null;
    });
    root.addEventListener("pointerleave",function(event){
      if(panel.hidden || (event.pointerType !== "mouse" && event.pointerType !== "pen")) return;
      if(themeLeaveTimer !== null) clearTimeout(themeLeaveTimer);
      themeLeaveTimer = setTimeout(function(){
        themeLeaveTimer = null;
        if(!root.matches(":hover") && !panel.hidden){
          var focusInside = panel.contains(document.activeElement);
          close();
          if(focusInside) toggle.focus({preventScroll:true});
        }
      }, 360);
    });
    document.addEventListener("pointerdown",function(event){
      if(!panel.hidden && !root.contains(event.target)) close();
    });
    document.addEventListener("keydown",function(event){
      if(event.key === "Escape" && !panel.hidden){
        close();
        toggle.focus();
      }
    });
    syncMenu();
  }
  // Shared feedback is independent of theme selection and feature logic.
  // Refresh indicators stop only when the actual asynchronous operation settles.
  window.BPVFeedback = Object.freeze({
    run:async function(button,action){
      if(!button || button.classList.contains("bpv-refreshing"))return;
      var wasDisabled=button.disabled;
      button.classList.add("bpv-refreshing");
      button.setAttribute("aria-busy","true");
      button.disabled=true;
      try{return await action();}
      finally{
        button.classList.remove("bpv-refreshing");
        button.removeAttribute("aria-busy");
        button.disabled=wasDisabled;
      }
    }
  });
  document.addEventListener("click",function(event){
    var button=event.target.closest("button,.bpv-side-link,.bpv-pill-link");
    if(!button || button.disabled)return;
    button.classList.add("bpv-clicked");
    setTimeout(function(){button.classList.remove("bpv-clicked")},150);
  },true);
  // Shared, theme-aware native <dialog> experience. Keep an explicit second
  // step for money movements, irreversible deletes, and public moderation.
  // No automatic acceptance on Escape/backdrop; these resolve as cancelled.
  var bpvDialogQueue=Promise.resolve();
  function bpvAsk(message,options){
    options=options||{};
    var task=function(){return new Promise(function(resolve){
      var dialog=document.createElement("dialog");
      dialog.className="bpv-dialog";
      dialog.setAttribute("aria-label",options.title||"Confirm action");
      var form=document.createElement("form");
      form.method="dialog";
      form.className="bpv-dialog-content";
      var symbol=document.createElement("span");
      symbol.className="bpv-dialog-icon"+(options.danger?" is-danger":"");
      symbol.textContent=options.danger?"!":options.input?"✎":"✓";
      symbol.setAttribute("aria-hidden","true");
      var heading=document.createElement("h2");
      heading.textContent=options.title||(options.input?"Enter details":options.danger?"Please confirm":"Confirm action");
      var details=document.createElement("p");
      details.className="bpv-dialog-message";
      details.textContent=String(message);
      var controls=document.createElement("div");
      controls.className="bpv-dialog-actions";
      var cancel=document.createElement("button");
      cancel.type="button";cancel.className="bpv-dialog-cancel";cancel.textContent="Cancel";
      var okay=document.createElement("button");
      okay.type="submit";okay.className="bpv-dialog-okay";
      if(options.danger)okay.classList.add("is-danger");
      okay.textContent=options.okLabel||(options.input?"Continue":options.notice?"Got it":"Confirm");
      var field=null;
      form.append(symbol,heading,details);
      if(options.input){
        field=options.multiline?document.createElement("textarea"):document.createElement("input");
        field.className="bpv-dialog-field";
        if(!options.multiline)field.type="text";
        field.value=String(options.defaultValue||"");
        field.placeholder=options.placeholder||"Enter details";
        field.autocomplete="off";
        if(options.required)field.required=true;
        form.append(field);
      }
      if(!options.notice)controls.append(cancel);
      controls.append(okay);form.append(controls);dialog.append(form);
      document.body.append(dialog);
      var done=false;
      function finish(value){
        if(done)return;
        done=true;
        dialog.close();
        dialog.remove();
        resolve(value);
      }
      cancel.addEventListener("click",function(){finish(null)});
      dialog.addEventListener("cancel",function(event){event.preventDefault();finish(null)});
      dialog.addEventListener("click",function(event){if(event.target===dialog&&!options.notice)finish(null)});
      form.addEventListener("submit",function(event){
        event.preventDefault();
        if(field&&options.required&&!field.value.trim()){field.focus();return}
        finish(options.input?field.value:true);
      });
      try{dialog.showModal();(field||okay).focus()}
      catch(error){dialog.remove();resolve(null)}
    })};
    var answer=bpvDialogQueue.then(task,task);
    bpvDialogQueue=answer.then(function(){},function(){});
    return answer;
  }
  window.BPVDialogs=Object.freeze({
    confirm:function(message,options){return bpvAsk(message,options).then(function(v){return v===true})},
    prompt:function(message,defaultValue,options){
      return bpvAsk(message,Object.assign({input:true,defaultValue:defaultValue||""},options||{}))
    },
    alert:function(message,options){return bpvAsk(message,Object.assign({notice:true},options||{}))}
  });
  // One interaction layer for every page and every theme. It never changes
  // account privileges, market results, backend data or financial actions.
  var uiRoot=null, uiToast=null, toastTimer=null, navigationBar=null;
  var uiOnline=true;
  function ensureUI(){
    if(!document.body)return false;
    if(uiRoot)return true;
    uiRoot=document.createElement("div");
    uiRoot.id="bpv-ui-root";
    uiRoot.setAttribute("aria-label","BPV interaction messages");
    uiToast=document.createElement("div");
    uiToast.id="bpv-live-toast";
    uiToast.className="bpv-toast";
    uiToast.hidden=true;
    uiToast.setAttribute("role","status");
    uiToast.setAttribute("aria-live","polite");
    var content=document.createElement("span");
    content.className="bpv-toast-text";
    var dismiss=document.createElement("button");
    dismiss.className="bpv-toast-dismiss";
    dismiss.type="button";
    dismiss.textContent="×";
    dismiss.setAttribute("aria-label","Dismiss message");
    dismiss.addEventListener("click",function(){hideToast()});
    uiToast.append(content,dismiss);
    var back=document.createElement("button");
    back.type="button";
    back.id="bpv-back-to-top";
    back.textContent="↑";
    back.title="Back to top";
    back.setAttribute("aria-label","Scroll back to top");
    back.addEventListener("click",function(){
      window.scrollTo({top:0,behavior:window.matchMedia("(prefers-reduced-motion: reduce)").matches?"instant":"smooth"});
    });
    navigationBar=document.createElement("div");
    navigationBar.id="bpv-navigation-progress";
    navigationBar.setAttribute("aria-hidden","true");
    uiRoot.append(navigationBar,uiToast,back);
    document.body.append(uiRoot);
    function onScroll(){back.classList.toggle("is-visible",window.scrollY>550)}
    window.addEventListener("scroll",onScroll,{passive:true});
    onScroll();
    return true;
  }
  function hideToast(){
    if(!uiToast)return;
    uiToast.hidden=true;
    if(toastTimer)clearTimeout(toastTimer);
    toastTimer=null;
  }
  function showToast(message,options){
    options=options||{};
    if(!ensureUI())return;
    var text=String(message||"").trim();
    if(!text)return;
    // Display only explicit public-facing feedback; never scrape form values,
    // activation tokens, credentials or private page content.
    var textNode=uiToast.querySelector(".bpv-toast-text");
    if(!textNode)return;
    textNode.textContent=text.slice(0,240);
    uiToast.dataset.kind=options.kind==="error"?"error":options.kind==="info"?"info":"success";
    uiToast.hidden=false;
    uiToast.setAttribute("role",options.kind==="error"?"alert":"status");
    if(toastTimer)clearTimeout(toastTimer);
    toastTimer=setTimeout(hideToast,options.kind==="error"?6500:4200);
  }
  function progressStart(){
    if(!ensureUI())return;
    navigationBar.classList.add("is-loading");
  }
  function progressStop(){
    if(navigationBar)navigationBar.classList.remove("is-loading");
  }
  function setOnlineState(online){
    if(uiOnline===online)return;
    uiOnline=online;
    if(online)showToast("Connection restored. You can refresh your results.",{kind:"success"});
    else showToast("You're offline. Saved pages remain visible, but updates need a connection.",{kind:"error"});
  }
  var BPVUI=Object.freeze({toast:showToast,progressStart:progressStart,progressStop:progressStop});
  window.BPVUI=BPVUI;
  // Only interactive dropdown menus auto-close; informational <details>
  // accordions (history, VIP picks, support, analytics) remain user-controlled.
  // Dynamic pages can opt in using details[data-bpv-dropdown-dismiss].
  function setupAutoDismissDropdowns(){
    var targets=document.querySelectorAll("details.patternLeaguePicker, details[data-bpv-dropdown-dismiss]");
    targets.forEach(function(dropdown){
      if(dropdown.dataset.bpvDismissBound==="true")return;
      dropdown.dataset.bpvDismissBound="true";
      var leaveTimer=null;
      function cancel(){
        if(leaveTimer!==null)clearTimeout(leaveTimer);
        leaveTimer=null;
      }
      dropdown.addEventListener("pointerenter",cancel);
      dropdown.addEventListener("pointerleave",function(event){
        if(!dropdown.open || (event.pointerType!=="mouse" && event.pointerType!=="pen"))return;
        cancel();
        leaveTimer=setTimeout(function(){
          leaveTimer=null;
          if(dropdown.open && !dropdown.matches(":hover")){
            var active=document.activeElement;
            var focusInside=dropdown.contains(active) && active!==dropdown.querySelector("summary");
            dropdown.open=false;
            if(focusInside){
              var summary=dropdown.querySelector("summary");
              if(summary)summary.focus({preventScroll:true});
            }
          }
        },360);
      });
      dropdown.addEventListener("toggle",function(){if(!dropdown.open)cancel()});
      document.addEventListener("pointerdown",function(event){
        if(dropdown.open && !dropdown.contains(event.target)){
          cancel();dropdown.open=false;
        }
      });
      document.addEventListener("keydown",function(event){
        if(dropdown.open && event.key==="Escape"){
          cancel();dropdown.open=false;
          var summary=dropdown.querySelector("summary");
          if(summary)summary.focus({preventScroll:true});
        }
      });
    });
  }
  function initInteractions(){
    ensureUI();
    setupAutoDismissDropdowns();
    // Show only true route transitions. In-page tabs and submit actions are
    // not navigation and must not produce fake network progress.
    document.addEventListener("click",function(event){
      if(event.defaultPrevented||event.button!==0||event.metaKey||event.ctrlKey||event.shiftKey||event.altKey)return;
      var a=event.target.closest("a[href]");
      if(!a||a.target==="_blank"||a.hasAttribute("download"))return;
      try{
        var url=new URL(a.href,location.href);
        if(url.origin===location.origin&&
          (url.pathname!==location.pathname||url.search!==location.search))progressStart();
      }catch(_){}
    });
    window.addEventListener("pageshow",progressStop);
    window.addEventListener("pagehide",progressStop);
    window.addEventListener("online",function(){setOnlineState(true)});
    window.addEventListener("offline",function(){setOnlineState(false)});
    if(!navigator.onLine){uiOnline=false;showToast("You're offline. Live data is unavailable until your connection returns.",{kind:"error"})}
    // Animate buttons and tappable action surfaces only on a deliberate
    // pointer press, never on passive load or repeated background updates.
    document.addEventListener("pointerdown",function(event){
      if(event.button!==0||window.matchMedia("(prefers-reduced-motion: reduce)").matches)return;
      var target=event.target.closest("button,.btn,[role='button']");
      if(!target||target.disabled||target.getAttribute("aria-disabled")==="true")return;
      var bounds=target.getBoundingClientRect();
      if(!bounds.width||!bounds.height)return;
      var diameter=Math.max(bounds.width,bounds.height)*1.7;
      var ripple=document.createElement("span");
      ripple.className="bpv-touch-ripple";
      ripple.setAttribute("aria-hidden","true");
      ripple.style.width=diameter+"px";
      ripple.style.height=diameter+"px";
      ripple.style.left=event.clientX-bounds.left-diameter/2+"px";
      ripple.style.top=event.clientY-bounds.top-diameter/2+"px";
      target.classList.add("bpv-ripple-host");
      target.append(ripple);
      ripple.addEventListener("animationend",function(){ripple.remove()},{once:true});
    },{passive:true});
    // Useful immediate input feedback without forcing a form to submit.
    document.addEventListener("input",function(event){
      var control=event.target;
      if(!control.matches||!control.matches("input,textarea,select"))return;
      if(control.type==="password"||control.type==="hidden")return;
      if(control.required&&control.willValidate){
        control.classList.add("bpv-field-touched");
        control.setAttribute("aria-invalid",String(!control.checkValidity()));
      }
    });
    document.addEventListener("change",function(event){
      var el=event.target;
      if(!el.matches||!el.matches("select, input[type=checkbox], input[type=radio]"))return;
      var card=el.closest(".strategy,.card,.patternMarketRow,.plan,.premiumViewTabs");
      if(card){
        card.classList.remove("bpv-just-changed");
        void card.offsetWidth;
        card.classList.add("bpv-just-changed");
      }
    });
    // File selections show a truthful, locally-derived summary. Never upload,
    // log, preview or transmit a receipt merely because it was selected.
    document.addEventListener("change",function(event){
      var input=event.target;
      if(!input.matches||!input.matches('input[type="file"]'))return;
      var files=input.files;
      var id=input.id||input.name||"attachment";
      var note=input.nextElementSibling;
      if(!note||!note.classList.contains("bpv-file-selection")){
        note=document.createElement("small");
        note.className="bpv-file-selection";
        note.setAttribute("role","status");
        note.setAttribute("aria-live","polite");
        input.insertAdjacentElement("afterend",note);
      }
      if(!files||!files.length){note.textContent="No file selected";return;}
      var total=0;
      for(var i=0;i<files.length;i++)total+=files[i].size||0;
      var first=files[0].name||"File";
      var label=files.length===1?first:(files.length+" files selected");
      var size=total<1024?total+" B":total<1048576?(total/1024).toFixed(1)+" KB":(total/1048576).toFixed(2)+" MB";
      note.textContent=label+" · "+size;
      if(input.accept&&files.length===1){
        // Browser accept is only a picker hint; server validation stays authoritative.
        note.title="File type and size are checked when submitted";
      }
    });
    document.addEventListener("animationend",function(event){
      if(event.target.classList&&event.target.classList.contains("bpv-just-changed"))
        event.target.classList.remove("bpv-just-changed");
    });
  }
  if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",initInteractions,{once:true});
  else initInteractions();

  window.BPVThemes = Object.freeze({
    getChoice:function(){return selected;},
    getActive:function(){return current;},
    setTheme:function(name){return setTheme(name,true);},
    available:OPTIONS.map(function(x){return x.id;})
  });
  if(document.readyState === "loading") document.addEventListener("DOMContentLoaded",makePicker,{once:true});
  else makePicker();
})();
