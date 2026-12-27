let state = null;
let selected = null;   
let targets = [];      

function render() {
  drawBoard(state, selected, targets);
}

function clearSelection() {
  selected = null;
  targets = [];
}

function askPromotion(color) {
  return new Promise((resolve) => {
    const box = document.getElementById("promo");
    box.innerHTML = "";
    for (const type of ["Queen", "Rook", "Bishop", "Knight"]) {
      const b = document.createElement("button");
      b.textContent = SYMBOLS[color][type];
      b.onclick = () => {
        box.classList.add("hidden");
        resolve(type);
      };
      box.appendChild(b);
    }
    box.classList.remove("hidden");
  });
}

async function onSquareClick(row, col) {
    if (selected && targets.some(t => t[0] === row && t[1] === col)) {
    const piece = state.board[selected[0]][selected[1]];
    let promotion = null;
    if (piece.type === "Pawn" && (row === 0 || row === 7)) {
      promotion = await askPromotion(piece.color);   // wait for the player's choice
    }
    const result = await postMove(selected, [row, col], promotion);
    if (result.ok) state = result;
    clearSelection();
    render();
    return;
  }
  const piece = state.board[row][col];
  if (piece && piece.color === state.turn) {
    selected = [row, col];
    targets = await getMoves(row, col);
    render();
    return;
  }
  clearSelection();
  render();
}

document.getElementById("board").addEventListener("click", (e) => {
  const sq = e.target.closest(".square");
  if (!sq) return;
  onSquareClick(Number(sq.dataset.row), Number(sq.dataset.col));
});

document.getElementById("undo").addEventListener("click", async () => {
  const result = await postUndo();
  if (result.ok) state = result;
  clearSelection();
  render();
});

document.getElementById("reset").addEventListener("click", async () => {
  state = await postReset();
  clearSelection();
  render();
});

(async function init() {
  state = await getState();
  render();
})();