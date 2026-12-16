const raiz = document.body.dataset.raiz;

// ---- Índice lateral: cerrado en el móvil, marca el apartado que se está leyendo
const indice = document.querySelector(".indice");
if (indice) {
  const ancho = matchMedia("(min-width: 62rem)");
  const ajustar = () => { indice.open = ancho.matches; };
  ancho.addEventListener("change", ajustar);
  ajustar();

  const enlaces = new Map([...indice.querySelectorAll("a")].map(a => [decodeURIComponent(a.hash.slice(1)), a]));
  const titulos = [...enlaces.keys()].map(id => document.getElementById(id)).filter(Boolean);
  let actual;
  const marcar = () => {
    const ahora = titulos.findLast(t => t.getBoundingClientRect().top < 140) ?? titulos[0];
    if (ahora === actual) return;
    actual = ahora;
    indice.querySelector("[aria-current]")?.removeAttribute("aria-current");
    const a = enlaces.get(ahora.id);
    a.setAttribute("aria-current", "true");
    if (ancho.matches) indice.scrollTo({ top: a.offsetTop - indice.clientHeight / 2 });
  };
  addEventListener("scroll", marcar, { passive: true });
  marcar();
  indice.addEventListener("click", e => { if (e.target.closest("a") && !ancho.matches) indice.open = false; });
}

// ---- Botón de copiar en los bloques de comandos, sin el símbolo de la terminal
const soloComandos = texto => {
  const lineas = texto.trimEnd().split("\n");
  const todasRoot = lineas.every(l => !l.trim() || l.startsWith("# "));
  return lineas.map(l => todasRoot ? l.replace(/^# /, "") : l.replace(/^(\$|[\w.\-]+(\([\w\-]+\))?[#>]) /, "")).join("\n");
};
for (const pre of document.querySelectorAll(".texto pre:not(.mermaid)")) {
  const caja = document.createElement("div");
  caja.className = "codigo";
  pre.replaceWith(caja);
  const boton = document.createElement("button");
  boton.type = "button";
  boton.textContent = "Copiar";
  boton.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(soloComandos(pre.innerText));
      boton.textContent = "Copiado";
    } catch {
      boton.textContent = "No se ha podido copiar";
    }
    setTimeout(() => { boton.textContent = "Copiar"; }, 1600);
  });
  caja.append(pre, boton);
}

// ---- Capturas ampliadas
const visor = document.querySelector(".visor");
document.addEventListener("click", e => {
  const a = e.target.closest("a.ampliar");
  if (!a || e.ctrlKey || e.metaKey || e.shiftKey) return;
  e.preventDefault();
  const img = a.querySelector("img");
  const grande = visor.querySelector("img");
  grande.src = a.href;
  grande.alt = img.alt;
  visor.querySelector("p").textContent = a.closest("figure")?.querySelector("figcaption")?.textContent ?? img.alt;
  visor.showModal();
});
visor.addEventListener("click", e => { if (!e.target.closest("button")) visor.close(); });

// ---- Buscador
const buscador = document.querySelector(".buscador");
const caja = buscador.querySelector("input");
const lista = buscador.querySelector(".resultados");
const limpio = t => t.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase();
let datos;

async function abrir() {
  buscador.showModal();
  caja.select();
  if (datos) return;
  try {
    const r = await fetch(raiz + "web/buscador.json");
    datos = (await r.json()).map(d => ({ ...d, lt: limpio(d.t + " " + d.p), lx: limpio(d.x) }));
    buscar();
  } catch {
    lista.textContent = "No se ha podido cargar el buscador. Recarga la página.";
  }
}

function buscar() {
  const palabras = limpio(caja.value).split(/\s+/).filter(Boolean);
  lista.replaceChildren();
  if (!datos || !palabras.length) return;
  const hallados = datos
    .map(d => ({ d, v: palabras.every(p => d.lt.includes(p) || d.lx.includes(p))
      ? palabras.reduce((s, p) => s + (d.lt.includes(p) ? 5 : 1), 0) : 0 }))
    .filter(h => h.v).sort((a, b) => b.v - a.v);
  if (!hallados.length) {
    lista.textContent = `No hay nada con «${caja.value}». Prueba con menos palabras.`;
    return;
  }
  for (const { d } of hallados.slice(0, 20)) {
    const a = document.createElement("a");
    a.href = raiz + d.u;
    const titulo = document.createElement("b");
    titulo.textContent = d.t || d.p;
    const donde = document.createElement("small");
    donde.textContent = d.p;
    const trozo = document.createElement("span");
    const i = Math.max(0, d.lx.indexOf(palabras[0]) - 50);
    trozo.textContent = (i ? "…" : "") + d.x.slice(i, i + 150) + (d.x.length > i + 150 ? "…" : "");
    a.append(titulo, donde, trozo);
    lista.append(a);
  }
}

document.querySelector(".buscar").addEventListener("click", abrir);
caja.addEventListener("input", buscar);
caja.addEventListener("keydown", e => {
  if (e.key === "Enter") { e.preventDefault(); lista.querySelector("a")?.click(); }
});
lista.addEventListener("click", e => { if (e.target.closest("a")) buscador.close(); });
buscador.addEventListener("click", e => { if (e.target === buscador) buscador.close(); });
addEventListener("keydown", e => {
  if (e.key === "/" && !e.target.closest("input, textarea") && !document.querySelector("dialog[open]")) {
    e.preventDefault();
    abrir();
  }
});
