// Dibuja los esquemas escritos con ```mermaid, igual que hace GitHub.
const mermaid = (await import("https://cdn.jsdelivr.net/npm/mermaid@12.4.1/dist/mermaid.esm.min.mjs")).default;
const oscuro = matchMedia("(prefers-color-scheme: dark)").matches;
await document.fonts.ready;
mermaid.initialize({
  startOnLoad: false,
  theme: oscuro ? "dark" : "neutral",
  fontFamily: "Archivo, system-ui, sans-serif",
});
for (const dibujo of document.querySelectorAll("pre.mermaid")) {
  try {
    await mermaid.run({ nodes: [dibujo] });
  } catch (error) {
    console.error("Esquema con errores:", error);
  }
}
