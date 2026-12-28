const el=(id)=>document.getElementById(id);
const escapeHtml=(v)=>String(v).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
async function refreshDashboard(){
  el("refresh").disabled=true;el("updated").textContent="Refreshing…";
  try{
    const responses=await Promise.all([fetch("/health"),fetch("/api/v1/platform"),fetch("/api/v1/spn/expiring?within_days=30")]);
    if(responses.some(r=>!r.ok))throw new Error("API request failed");
    const [health,platform,report]=await Promise.all(responses.map(r=>r.json()));
    el("api-status").textContent=health.status==="healthy"?"Operational":"Unavailable";
    el("api-detail").textContent=health.service+" · "+health.version;
    el("spn-total").textContent=report.total;
    el("spn-soon").textContent=report.summary.expiring_soon+report.summary.expires_today;
    el("spn-expired").textContent=report.summary.expired;
    el("spn-rows").innerHTML=report.items.map(x=>`<tr><td>${escapeHtml(x.application)}</td><td>${escapeHtml(x.owner_team)}</td><td>${new Date(x.expires_at).toLocaleDateString()}</td><td>${x.days_remaining}</td><td><span class="pill ${x.status}">${escapeHtml(x.status.replaceAll("_"," "))}</span></td></tr>`).join("");
    el("module-grid").innerHTML=platform.modules.map(x=>`<article class="module"><strong>${escapeHtml(x.name.replaceAll("-"," "))}</strong><span>Mode: ${escapeHtml(x.mode||"platform")}</span><em>${escapeHtml(x.status)}</em></article>`).join("");
    el("updated").textContent="Updated "+new Date().toLocaleTimeString();
  }catch(error){el("api-status").textContent="Unavailable";el("api-detail").textContent="Unable to reach API";el("updated").textContent="Refresh failed";console.error(error)}
  finally{el("refresh").disabled=false}
}
el("refresh").addEventListener("click",refreshDashboard);refreshDashboard();