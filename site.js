// Draws the board from github.com/mmccoy13/rpi-led-wordle on a 64x128 canvas,
// using that game's own layout and colors. style.css turns the pixels into LEDs.
const ANSWER = "MYLES";
const OFF = "#121212", OUTLINE = "#3a3a3c", MISS = "#141414", UNUSED = "#464646";
const GREEN = "#6aaa64", YELLOW = "#c9b458", WHITE = "#fff";
const FLIP_MS = 260, TILE = 10;

// 5x6 letters, one 5-bit number per row
const GLYPHS = {
  C: [14, 17, 16, 16, 17, 14], D: [30, 17, 17, 17, 17, 30], E: [31, 16, 30, 16, 16, 31],
  G: [14, 16, 19, 17, 17, 14], I: [14, 4, 4, 4, 4, 14], L: [16, 16, 16, 16, 16, 31],
  M: [17, 27, 21, 17, 17, 17], O: [14, 17, 17, 17, 17, 14], P: [30, 17, 30, 16, 16, 16],
  R: [30, 17, 30, 20, 18, 17], S: [15, 16, 14, 1, 1, 30], W: [17, 17, 17, 21, 27, 17],
  X: [17, 10, 4, 4, 10, 17], Y: [17, 10, 4, 4, 4, 4],
};
const KEYBOARD = ["QWERTYUIOP", "ASDFGHJKL", "ZXCVBNM"];

// No guess used here repeats a letter, so each letter can be scored on its own.
const score = (letter, col) =>
  ANSWER[col] === letter ? GREEN : ANSWER.includes(letter) ? YELLOW : MISS;

function drawLetter(ctx, letter, x, y) {
  ctx.fillStyle = WHITE;
  GLYPHS[letter].forEach((bits, row) => {
    for (let col = 0; col < 5; col++) {
      if (bits & (16 >> col)) ctx.fillRect(x + col, y + row, 1, 1);
    }
  });
}

// `progress` counts flipped tiles: 7.5 means one full row, two tiles, and a third halfway over.
function drawBoard(ctx, guesses, progress) {
  ctx.fillStyle = OFF;
  ctx.fillRect(0, 0, 64, 128);
  [..."WORDLE"].forEach((letter, i) => drawLetter(ctx, letter, 12 + i * 7, 5));

  const keyColors = {};
  for (let i = 0; i < 30; i++) {
    const row = Math.floor(i / 5), col = i % 5;
    const x = 3 + col * 12, y = 16 + row * 11;
    const letter = guesses[row]?.[col];
    const turn = Math.min(Math.max(progress - i, 0), 1);

    if (!letter || turn === 0) {
      ctx.strokeStyle = OUTLINE;
      ctx.strokeRect(x + .5, y + .5, TILE - 1, TILE - 1);
      continue;
    }
    const height = Math.round(Math.abs(1 - 2 * turn) * TILE);
    ctx.fillStyle = turn < .5 ? UNUSED : score(letter, col);
    ctx.fillRect(x, y + (TILE - height) / 2, TILE, height);
    if (height === TILE) drawLetter(ctx, letter, x + 2, y + 2);
    if (turn === 1 && keyColors[letter] !== GREEN) keyColors[letter] = score(letter, col);
  }

  KEYBOARD.forEach((keys, row) => {
    const left = Math.floor((64 - keys.length * 6 + 1) / 2);
    [...keys].forEach((key, i) => {
      ctx.fillStyle = keyColors[key] ?? UNUSED;
      ctx.fillRect(left + i * 6, 95 + row * 10, 5, 5);
    });
  });
}

const reducedMotion = matchMedia("(prefers-reduced-motion: reduce)").matches;

for (const canvas of document.querySelectorAll(".led")) {
  const ctx = canvas.getContext("2d");
  const guesses = canvas.dataset.guesses.split(" ");
  const total = guesses.length * 5;

  if (!("animate" in canvas.dataset) || reducedMotion) {
    drawBoard(ctx, guesses, total);
    continue;
  }
  let start;
  requestAnimationFrame(function frame(now) {
    start ??= now;
    const progress = Math.min((now - start) / FLIP_MS, total);
    drawBoard(ctx, guesses, progress);
    if (progress < total) requestAnimationFrame(frame);
  });
}

// Project panels. The URL hash follows the open panel, so #neco can be linked to
// directly and the Back button closes it.
function panelFor(hash) {
  const target = document.getElementById(hash.slice(1));
  return target instanceof HTMLDialogElement ? target : null;
}

function syncPanel() {
  document.querySelector("dialog[open]")?.close();
  panelFor(location.hash)?.showModal();
}

// Opening the panel here, not by following the link, lets focus return to the link on close.
for (const link of document.querySelectorAll('a[href^="#"]')) {
  const panel = panelFor(link.hash);
  if (!panel) continue;
  link.addEventListener("click", (event) => {
    event.preventDefault();
    history.pushState(null, "", link.hash);
    panel.showModal();
  });
}

for (const dialog of document.querySelectorAll("dialog")) {
  dialog.addEventListener("close", () => {
    if (location.hash === `#${dialog.id}`) history.replaceState(null, "", location.pathname + location.search);
  });
  // The dialog has no padding, so a click on the element itself is a click on the backdrop.
  dialog.addEventListener("click", (event) => {
    if (event.target === dialog) dialog.close();
  });
}
addEventListener("popstate", syncPanel);
syncPanel();
