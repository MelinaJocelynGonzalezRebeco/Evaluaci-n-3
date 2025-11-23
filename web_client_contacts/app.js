let accessToken = null;

function qs(id){ return document.getElementById(id); }

function getBaseUrl(){
  let url = qs("baseUrl").value.trim();
  if(url.endsWith("/")) url = url.slice(0,-1);
  return url;
}

function setStatus(id, msg){
  qs(id).textContent = msg || "";
}

async function login(){
  const base = getBaseUrl();
  const username = qs("username").value.trim();
  const password = qs("password").value;

  if(!base || !username || !password){
    setStatus("loginStatus","Completa URL, usuario y contraseña.");
    return;
  }
  setStatus("loginStatus","Conectando...");
  try{
    const resp = await fetch(base + "/api/auth/token/", {
      method:"POST",
      headers:{"Content-Type":"application/json"},
      body: JSON.stringify({username, password})
    });
    if(!resp.ok){
      const txt = await resp.text();
      throw new Error("Error "+resp.status+": "+txt);
    }
    const data = await resp.json();
    accessToken = data.access;
    setStatus("loginStatus","Token obtenido.");
    qs("loadContactsBtn").disabled = false;
  }catch(e){
    console.error(e);
    accessToken = null;
    qs("loadContactsBtn").disabled = true;
    setStatus("loginStatus","Error: "+e.message);
  }
}

async function loadContacts(){
  const base = getBaseUrl();
  if(!accessToken){
    setStatus("contactsStatus","Primero inicia sesión.");
    return;
  }
  setStatus("contactsStatus","Cargando...");
  try{
    const resp = await fetch(base + "/api/contacts/", {
      headers:{
        "Authorization":"Bearer "+accessToken,
        "Accept":"application/json"
      }
    });
    if(!resp.ok){
      const txt = await resp.text();
      throw new Error("Error "+resp.status+": "+txt);
    }
    const data = await resp.json();
    renderContacts(data);
    setStatus("contactsStatus","Se cargaron "+(data.length || 0)+" contactos.");
  }catch(e){
    console.error(e);
    setStatus("contactsStatus","Error: "+e.message);
  }
}

function renderContacts(contacts){
  const table = qs("contactsTable");
  const tbody = table.querySelector("tbody");
  tbody.innerHTML = "";
  if(!Array.isArray(contacts) || contacts.length===0){
    table.style.display = "none";
    return;
  }
  contacts.forEach(c=>{
    const tr = document.createElement("tr");
    const tags = (c.tags || []).map(t => (t.name || t)).join(", ");
    tr.innerHTML = "<td>"+(c.id ?? "")+"</td>"+
                   "<td>"+(c.name ?? "")+"</td>"+
                   "<td>"+(c.email ?? "")+"</td>"+
                   "<td>"+(c.phone ?? "")+"</td>"+
                   "<td>"+tags+"</td>";
    tbody.appendChild(tr);
  });
  table.style.display = "table";
}

window.addEventListener("DOMContentLoaded", ()=>{
  qs("loginBtn").addEventListener("click", login);
  qs("loadContactsBtn").addEventListener("click", loadContacts);
});
