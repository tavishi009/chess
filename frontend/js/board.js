const SYMBOLS = {
  white: { King: "♔", Queen: "♕", Rook: "♖", Bishop: "♗", Knight: "♘", Pawn: "♙" },
  black: { King: "♚", Queen: "♛", Rook: "♜", Bishop: "♝", Knight: "♞", Pawn: "♟" },
};

function drawBoard(state, selected, targets) {
  const boardDiv = document.getElementById("board");
  boardDiv.innerHTML = "";
  for (let r = 0; r < 8; r++) {
    for (let c = 0; c < 8; c++) {
      const sq = document.createElement("div");
      sq.className = "square " + ((r + c) % 2 === 0 ? "light" : "dark");
      sq.dataset.row = r;
      sq.dataset.col = c;
      const piece = state.board[r][c];
      if (piece) {
        sq.textContent = SYMBOLS[piece.color][piece.type];
        sq.classList.add("has-piece");
      }
      if (selected && selected[0] === r && selected[1] === c) {
        sq.classList.add("selected");
      }
      if (targets.some(t => t[0] === r && t[1] === c)) {
        sq.classList.add("target");
      }
      boardDiv.appendChild(sq);
    }
  }
  drawStatus(state);
}

function drawStatus(state) {
  const el = document.getElementById("status");
  const other = state.turn === "white" ? "Black" : "White";
  const turn = state.turn[0].toUpperCase() + state.turn.slice(1);
  if (state.status === "checkmate") {
    el.textContent = `Checkmate! ${other} wins.`;
  } else if (state.status === "stalemate") {
    el.textContent = "Stalemate. It's a draw.";
  } else if (state.status === "check") {
    el.textContent = `${turn} is in check!`;
  } else {
    el.textContent = `${turn}'s turn`;
  }
}