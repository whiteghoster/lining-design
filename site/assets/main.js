(function(){
  var cfg=window.ANVEON||{};
  window.dataLayer=window.dataLayer||[];
  function track(e,d){window.dataLayer.push(Object.assign({event:e,page:location.pathname},d||{}));}
  function store(k,v){try{if(v===undefined)return JSON.parse(sessionStorage.getItem(k));sessionStorage.setItem(k,JSON.stringify(v));}catch(e){return null;}}
  var q=new URLSearchParams(location.search),utm={};
  q.forEach(function(v,k){if(k.indexOf("utm_")===0)utm[k]=v;});
  var first=store("anveon_source")||{landing_page:location.pathname,referrer:document.referrer,utm:{}};
  if(Object.keys(utm).length)first.utm=utm;
  store("anveon_source",first);

  var t=document.querySelector(".toggle"),m=document.getElementById("menu");
  if(t){t.addEventListener("click",function(){var o=m.classList.toggle("open");t.setAttribute("aria-expanded",o);t.textContent=o?"Close":"Menu";});
    document.addEventListener("keydown",function(e){if(e.key==="Escape"&&m.classList.contains("open")){t.click();t.focus();}});}
  document.addEventListener("click",function(e){
    var a=e.target.closest("a");if(!a)return;
    if(a.classList.contains("btn"))track("cta_click",{label:a.textContent.trim()});
    if(/^(mailto|tel):/.test(a.getAttribute("href")))track("contact_click");
  });
  if(document.querySelector("[data-case]"))track("case_study_view",{type:"sample_plan"});

  var form=document.getElementById("brief-form");if(!form)return;
  var type=form.elements.enquiry_type,started=false;
  function routes(){
    ["Brand","Agency"].forEach(function(n){var s=document.getElementById("only-"+n.toLowerCase());s.hidden=s.disabled=type.value!==n;});
  }
  function fromHash(){var h=location.hash.slice(1);if(h==="brand")type.value="Brand";if(h==="agency"){type.value="Agency";form.elements.need.value="Agency partnership";}routes();}
  type.addEventListener("change",routes);window.addEventListener("hashchange",fromHash);fromHash();
  form.addEventListener("input",function(e){if(!started){started=true;track("form_start");}if(e.target.getAttribute("aria-invalid")==="true")check(e.target);});
  function check(el){
    if(!el.willValidate||!el.id)return true;
    var box=document.getElementById(el.id+"-err");if(!box)return true;
    var msg="",v=el.value.trim();
    if(el.required&&(el.type==="checkbox"?!el.checked:!v))msg=el.type==="checkbox"?"Tick this box so we can handle your enquiry.":(el.tagName==="SELECT"?"Choose an option.":"Fill in this field.");
    else if(el.type==="email"&&v&&!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v))msg="Enter an email like name@company.com.";
    box.textContent=msg;el.setAttribute("aria-invalid",msg?"true":"false");return !msg;
  }
  form.addEventListener("focusout",function(e){if(e.target.value)check(e.target);});
  form.addEventListener("change",function(e){if(e.target.getAttribute("aria-invalid")==="true")check(e.target);});
  var out=document.getElementById("result"),send=form.querySelector("[type=submit]");
  function show(title,text,copy){
    out.hidden=false;out.textContent="";
    var h=document.createElement("h3");h.textContent=title;var p=document.createElement("p");p.textContent=text;out.append(h,p);
    if(copy){var a=document.createElement("textarea");a.readOnly=true;a.value=copy;a.setAttribute("aria-label","Your brief");
      var b=document.createElement("button");b.type="button";b.className="btn";b.textContent="Copy my brief";
      b.onclick=function(){a.select();try{navigator.clipboard.writeText(copy).then(function(){b.textContent="Copied";},function(){});}catch(e){}};
      out.append(a,b);}
    out.focus();
  }
  form.addEventListener("submit",function(e){
    e.preventDefault();
    var bad=Array.prototype.filter.call(form.elements,function(el){return !el.matches(":disabled")&&!check(el);});
    if(bad.length){bad[0].focus();return;}
    if(form.elements.website.value)return;
    var data={};new FormData(form).forEach(function(v,k){if(k!=="website"&&v)data[k]=v;});
    var text=Object.keys(data).map(function(k){return k.replace(/_/g," ")+": "+data[k];}).join("\n");
    var alt=cfg.email?" You can also email it to "+cfg.email+".":"";
    if(!cfg.formEndpoint){show("Your brief has not been sent","Online delivery is not connected yet. Copy your brief so you don't lose it."+alt,text);return;}
    data.source=store("anveon_source")||first;send.disabled=true;send.textContent="Sending…";
    fetch(cfg.formEndpoint,{method:"POST",headers:{"Content-Type":"application/json",Accept:"application/json"},body:JSON.stringify(data)})
      .then(function(r){if(!r.ok)throw new Error(r.status);track("form_submit_success",{enquiry_type:data.enquiry_type});form.reset();routes();
        show("Brief received","Thanks for contacting ANVEON. Your brief has been received. We’ll review the details and get back to you if the project aligns with our capabilities and availability.");})
      .catch(function(err){console.error("Brief submission failed",err);track("form_submit_error");show("We couldn’t send your brief","Your details are still in the form. Try again, or copy the brief below."+alt,text);})
      .then(function(){send.disabled=false;send.textContent="Submit a Brief";});
  });
})();
