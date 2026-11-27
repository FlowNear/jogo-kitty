<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<title>🎀 Jogo dos 7 Erros — Sanrio 🎀</title>
<style>
  * { box-sizing: border-box; font-family: 'Courier New', Courier, monospace; user-select: none; }
  body { background: #2B1B2E; color: #fff; margin: 0; padding: 12px; display: flex; flex-direction: column; align-items: center; }
  h1 { color: #FF85B3; font-size: 1.35rem; text-align: center; margin: 8px 0; }
  .card { background: #3B243F; border: 2px solid #FF85B3; border-radius: 12px; padding: 14px; width: 100%; max-width: 720px; text-align: center; }
  .opcoes { display: flex; flex-wrap: wrap; justify-content: center; gap: 10px; margin: 10px 0; }
  button { background: #FF4D94; color: #fff; border: none; border-radius: 8px; padding: 10px 16px; font-size: 1rem; font-weight: bold; cursor: pointer; }
  button:active { transform: scale(0.97); }
  .btn-sec { background: #0099CC; }
  .btn-cinza { background: #555; }
  .status { font-weight: bold; font-size: 0.95rem; margin-bottom: 10px; line-height: 1.5; }
  .tabuleiros { display: flex; flex-wrap: wrap; justify-content: center; gap: 12px; }
  .quadro { background: #1C101E; border: 2px ridge #6A3D72; border-radius: 8px; padding: 8px; }
  .quadro-titulo { color: #FF85B3; font-weight: bold; font-size: 0.9rem; margin-bottom: 6px; }
  .grade { display: grid; grid-template-columns: repeat(16, 1fr); gap: 1px; }
  .celula { width: 18px; height: 22px; display: flex; align-items: center; justify-content: center; font-weight: bold; font-size: 15px; border-radius: 3px; }
  .clicavel { cursor: pointer; }
  .clicavel:hover { background: #4A2C4F; }
  .achado { background: #1E7E34 !important; color: #FFF !important; }
  .dica-destaque { background: #006680 !important; }
  .ranking { margin-top: 12px; background: #2B1B2E; border-radius: 8px; padding: 10px; font-size: 0.9rem; }
  @media (max-width: 420px) { .celula { width: 17px; height: 21px; font-size: 14px; } }
</style>
</head>
<body>
  <h1>🎀 JOGO DOS 7 ERROS — SANRIO 🎀</h1>
  <div id="app" class="card"></div>
<script>
const PERSONAGENS = [
  { nome: "Fase 1: Hello Kitty", tema: "kitty", arte: ["  /\\_/\\   (><)  "," /     \\  /  \\  ","|  o o  | \\__/  ","=   ^   =   *   "," \\_____/   .    ","  / | \\   / \\   "," /  |  \\ ( v )  ","|___|___| \\_/   ","  |   |         "," (_)_(_)  ~*~   "] },
  { nome: "Fase 2: My Melody", tema: "melody", arte: ["   /\\     /\\    ","  |  |   |  |   ","  |  |___|  |   "," /   (o)     \\  ","|   .  ^  .   | "," \\___________/  ","   /  | |  \\    ","  (___| |___)   ","  @  _| |_  @   "," ~~~~~~~~~~~~~~ "] },
  { nome: "Fase 3: Kuromi", tema: "kuromi", arte: ["  /\\       /\\   "," /o \\_____/ o\\  ","|    ( X )    | ","|   >  v  <   | "," \\___________/  ","   __|   |__    ","  (__| * |__)   ","     |___|      ","    (_) (_)     ","  *   ~*~   *   "] },
  { nome: "Fase 4: Cinnamoroll", tema: "cinna", arte: ["    _______     ","   /       \\    ","__/  o _ o  \\__ ","\\__    w    __/ ","   \\_______/    ","    /  |  \\     ","   (___|___)    ","     |   |      ","    (_) (_)  @  ","  ~   *   ~  |  "] },
  { nome: "Fase 5: Pompompurin", tema: "purin", arte: ["     (===)      ","    /     \\     ","   |  . .  |    ","  /|   Y   |\\   "," / |_______| \\  ","   /       \\    ","  |    *    |   ","  |_________|   ","    |_| |_|     ","   ~*~   ~*~    "] }
];
const TROCAS = {"o":"-","-":"=","=":"-",".":"o","|":"!","/":"\\","\\":"/","_":"=","*":"#","@":"%","~":"-","^":"v","v":"w","w":"v","X":"+":">","*":"<","Y":"T"};
const app = document.getElementById("app");
let estado = {}, timer = null;

function tocarSom(freq, dur) {
  try {
    const ctx = new (window.AudioContext || window.webkitAudioContext)();
    const osc = ctx.createOscillator();
    osc.frequency.value = freq;
    osc.connect(ctx.destination);
    osc.start();
    setTimeout(() => { osc.stop(); ctx.close(); }, dur);
  } catch(e) {}
}

function corCanonica(tema, lin, col) {
  if (tema === "kitty") return (col >= 9 && (lin === 0 || lin === 6)) ? "#FF2A55" : ((lin === 3 && col === 4) || col >= 9) ? "#FFD700" : "#FFFFFF";
  if (tema === "melody") return lin === 9 ? "#55E68A" : (lin === 3 && col >= 5 && col <= 7) ? "#FFD700" : ((lin === 3 || lin === 4) && col >= 3 && col <= 11) ? "#FFFFFF" : "#FF85B3";
  if (tema === "kuromi") return (lin === 2 && col >= 6 && col <= 8) ? "#FF66B2" : (lin === 3 && col >= 3 && col <= 11) ? "#FFFFFF" : lin === 9 ? "#FFD700" : "#B366FF";
  if (tema === "cinna") return (lin >= 8 || ((lin === 2 || lin === 3) && (col === 5 || col === 9))) ? "#4DD2FF" : "#FFFFFF";
  if (tema === "purin") return lin === 0 ? "#A0522D" : "#FFD633";
  return "#FFFFFF";
}

function menu() {
  clearInterval(timer);
  const rec = JSON.parse(localStorage.getItem("rec_kitty") || "[]");
  const listaRec = rec.length ? rec.map((r, i) => `<div>${i+1}º ${r.nome} [${r.dif}] — ${r.pts} pts (${r.tempo}s)</div>`).join("") : "Nenhum recorde ainda.";
  app.innerHTML = `
    <div class="opcoes">
      <label><input type="radio" name="dif" value="Fácil"> Fácil</label>
      <label><input type="radio" name="dif" value="Normal" checked> Normal (90s)</label>
      <label><input type="radio" name="dif" value="Difícil"> Difícil (60s | 2x)</label>
    </div>
    <label style="display:block;margin:10px 0;color:#FFD700"><input type="checkbox" id="aleat"> Modo Infinito (Erros Aleatórios)</label>
    <button onclick="iniciar()">▶ INICIAR JOGO</button>
    <div class="ranking"><strong style="color:#FFD700">🏆 TOP 5 RECORDES 🏆</strong>${listaRec}</div>`;
}

function gerarFase(p, aleat) {
  const orig = p.arte.map(l => l.split("")), mod = p.arte.map(l => l.split(""));
  let cand = [];
  orig.forEach((l, r) => l.forEach((ch, c) => { if (TROCAS[ch]) cand.push([r, c, ch]); }));
  if (!aleat) cand = cand.filter((_, i) => i % 2 === 0);
  else cand.sort(() => Math.random() - 0.5);
  const difs = {};
  cand.slice(0, 7).forEach(([r, c, ch]) => { mod[r][c] = TROCAS[ch]; difs[`${r},${c}`] = true; });
  return { nome: p.nome, tema: p.tema, orig, mod, difs };
}

function iniciar() {
  const dif = document.querySelector('input[name="dif"]:checked').value;
  const aleat = document.getElementById("aleat").checked;
  const cfg = dif === "Fácil" ? [8, 4, null, 1] : dif === "Normal" ? [6, 3, 90, 1.5] :;
  let lista = [...PERSONAGENS];
  if (aleat) lista.sort(() => Math.random() - 0.5);
  estado = { dif, vidas: cfg, vidasMax: cfg, dicas: cfg, tempoBase: cfg, mult: cfg, pontos: 0, combo: 0, tempoTotal: 0, fases: lista.map(p => gerarFase(p, aleat)), idx: 0 };
  abrirFase();
}

function abrirFase() {
  clearInterval(timer);
  const f = estado.fases[estado.idx];
  estado.achados = {}; estado.dicaCel = null; estado.restante = estado.tempoBase;
  renderJogo();
  timer = setInterval(() => {
    estado.tempoTotal++;
    if (estado.restante !== null) {
      estado.restante--;
      if (estado.restante <= 0) { clearInterval(timer); alert("⏰ O tempo acabou! Game Over."); menu(); return; }
    }
    atualizarTopo();
  }, 1000);
}

function atualizarTopo() {
  const f = estado.fases[estado.idx];
  const t = estado.restante !== null ? ` | ⏱️ ${estado.restante}s` : "";
  const c = estado.combo > 1 ? ` | 🔥 ${estado.combo}x` : "";
  document.getElementById("topo").innerText = `${f.nome} | ♥ ${estado.vidas}/${estado.vidasMax} | 💡 ${estado.dicas} | ⭐ ${estado.pontos} pts${t}${c} | Erros: ${Object.keys(estado.achados).length}/7`;
}

function renderJogo() {
  const f = estado.fases[estado.idx];
  const montarGrade = (mat, clicavel) => mat.map((linha, r) => linha.map((ch, c) => {
    const k = `${r},${c}`, cor = corCanonica(f.tema, r, c);
    const cls = `celula ${clicavel ? "clicavel" : ""} ${estado.achados[k] ? "achado" : ""} ${estado.dicaCel === k ? "dica-destaque" : ""}`;
    const ev = clicavel ? `onclick="clicar(${r},${c})"` : "";
    return `<div class="${cls}" style="color:${cor}" ${ev}>${ch === " " ? "&nbsp;" : ch}</div>`;
  }).join("")).join("");

  app.innerHTML = `
    <div id="topo" class="status"></div>
    <div class="tabuleiros">
      <div class="quadro"><div class="quadro-titulo">ORIGINAL</div><div class="grade">${montarGrade(f.orig, false)}</div></div>
      <div class="quadro"><div class="quadro-titulo">7 ERROS (Toque no erro!)</div><div class="grade">${montarGrade(f.mod, true)}</div></div>
    </div>
    <div class="opcoes" style="margin-top:12px">
      <button class="btn-sec" onclick="usarDica()">💡 Dica (-30 pts)</button>
      <button class="btn-cinza" onclick="menu()">🏠 Menu</button>
    </div>`;
  atualizarTopo();
}

function usarDica() {
  if (estado.dicas <= 0) return alert("Sem dicas!");
  const f = estado.fases[estado.idx];
  const faltam = Object.keys(f.difs).filter(k => !estado.achados[k]);
  estado.dicaCel = faltam[Math.floor(Math.random() * faltam.length)];
  estado.dicas--; estado.pontos = Math.max(0, estado.pontos - 30);
  renderJogo();
}

function clicar(r, c) {
  const k = `${r},${c}`, f = estado.fases[estado.idx];
  if (estado.achados[k]) return;
  if (f.difs[k]) {
    tocarSom(880, 120);
    estado.achados[k] = true; estado.combo++;
    estado.pontos += Math.round(100 * estado.mult * (1 + (estado.combo - 1) * 0.25));
    if (Object.keys(estado.achados).length === 7) {
      tocarSom(1200, 220);
      estado.pontos += Math.round(150 * estado.mult);
      estado.idx++;
      if (estado.idx < estado.fases.length) { alert("✨ Fase concluída!"); abrirFase(); }
      else vitoria();
    } else renderJogo();
  } else {
    tocarSom(220, 180);
    estado.vidas--; estado.combo = 0; estado.pontos = Math.max(0, estado.pontos - 20);
    if (estado.vidas <= 0) { clearInterval(timer); alert(`💔 Game Over! Pontos: ${estado.pontos}`); menu(); }
    else atualizarTopo();
  }
}

function vitoria() {
  clearInterval(timer);
  estado.pontos += estado.vidas * 50;
  const nome = prompt(`🎉 VOCÊ ZEROU! Pontos: ${estado.pontos}\nDigite seu nome para o ranking:`) || "Jogador(a)";
  const rec = JSON.parse(localStorage.getItem("rec_kitty") || "[]");
  rec.push({ nome, dif: estado.dif, pts: estado.pontos, tempo: estado.tempoTotal });
  rec.sort((a, b) => b.pts - a.pts || a.tempo - b.tempo);
  localStorage.setItem("rec_kitty", JSON.stringify(rec.slice(0, 5)));
  menu();
}
menu();
</script>
</body>
</html>
