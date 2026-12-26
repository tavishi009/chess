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

async function onSquareClick(row, col) {
  if (selected && targets.some(t => t[0] === row && t[1] === col)) {
    const result = await postMove(selected, [row, col]);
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