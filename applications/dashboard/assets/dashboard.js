const el=(id)=>document.getElementById(id);
const escapeHtml=(value)=>String(value??"").replace(/[&<>"']/g,char=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[char]));
let spnItems=[];
function renderSpnRows(){
  const filter=el("spn-filter").value;
  const items=filter==="all"?spnItems:spnItems.filter(item=>item.status===filter);
  el("record-count").textContent=items.length+" of "+spnItems.length+" records";
  if(!items.length){
    el("spn-rows").innerHTML='<tr><td colspan="5" class="empty-state">No records match this filter.</td></tr>';
    return;
  }
  el("spn-rows").innerHTML=items.map(item=>{
    const status=String(item.status||"unknown");
    const days=Number(item.days_remaining);
    return `<tr><td>${escapeHtml(item.application)}</td><td>${escapeHtml(item.owner_team)}</td><td>${new Date(item.expires_at).toLocaleDateString()}</td><td>${Number.isFinite(days)?days:"—"}</td><td><span class="pill ${escapeHtml(status)}">${escapeHtml(status.replaceAll("_"," "))}</span></td></tr>`;
  }).join("");
}
async function refreshDashboard(){
  const refresh=el("refresh");
  refresh.disabled=true;
  el("updated").textContent="Refreshing data…";
  try{
    const responses=await Promise.all([
      fetch("/health",{headers:{Accept:"application/json"}}),
      fetch("/api/v1/platform",{headers:{Accept:"application/json"}}),
      fetch("/api/v1/spn/expiring?within_days=30",{headers:{Accept:"application/json"}})
    ]);
    if(responses.some(response=>!response.ok))throw new Error("One or more API requests failed");
    const [health,platform,report]=await Promise.all(responses.map(response=>response.json()));
    const healthy=health.status==="healthy";
    el("api-status").textContent=healthy?"Operational":"Unavailable";
    el("api-status").classList.toggle("value-good",healthy);
    el("api-detail").textContent=health.service+" · "+health.version;
    el("spn-total").textContent=report.total??0;
    el("spn-soon").textContent=(report.summary?.expiring_soon??0)+(report.summary?.expires_today??0);
    el("spn-expired").textContent=report.summary?.expired??0;
    spnItems=Array.isArray(report.items)?report.items:[];
    renderSpnRows();
    const modules=Array.isArray(platform.modules)?platform.modules:[];
    el("module-count").textContent=modules.length+" modules";
    el("module-grid").innerHTML=modules.map(module=>{
      const status=String(module.status||"unknown");
      const mode=module.mode||"platform";
      return `<article class="module"><strong>${escapeHtml(String(module.name||"Module").replaceAll("-"," "))}</strong><span>Mode: ${escapeHtml(mode)}</span><em class="${escapeHtml(status)}">${escapeHtml(status)}</em></article>`;
    }).join("")||'<div class="module-placeholder">No modules are currently reported.</div>';
    el("updated").textContent="Last updated "+new Date().toLocaleTimeString();
  }catch(error){
    el("api-status").textContent="Unavailable";
    el("api-status").classList.remove("value-good");
    el("api-detail").textContent="Unable to reach API";
    el("updated").textContent="Refresh failed · Check API availability";
    el("record-count").textContent="Inventory unavailable";
    el("spn-rows").innerHTML='<tr><td colspan="5" class="empty-state">Unable to load SPN inventory. Try refreshing.</td></tr>';
    el("module-grid").innerHTML='<div class="module-placeholder">Platform modules could not be loaded.</div>';
    console.error("Dashboard refresh failed:",error);
  }finally{
    refresh.disabled=false;
  }
}
el("refresh").addEventListener("click",refreshDashboard);
el("spn-filter").addEventListener("change",renderSpnRows);
refreshDashboard();
