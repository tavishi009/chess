async function getState() {
  const res = await fetch("/api/state");
  return res.json();
}

async function getMoves(row, col) {
  const res = await fetch(`/api/moves?row=${row}&col=${col}`);
  return res.json();   
}

async function postMove(from, to, promotion = null) {
  const res = await fetch("/api/move", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ from, to, promotion }),
  });
  return res.json();
}

async function postUndo() {
  const res = await fetch("/api/undo", { method: "POST" });
  return res.json();
}

async function postReset() {
  const res = await fetch("/api/reset", { method: "POST" });
  return res.json();
}