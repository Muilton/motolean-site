// Phones: tables turn into one card per row with no sideways scrolling (see compare.css);
// each cell gets the name of its column, read from the table head of this page (so it is already translated).
document.querySelectorAll(".tbl table").forEach(table => {
  const heads = [...table.querySelectorAll("thead th, thead td")].map(h => h.textContent.trim());
  table.querySelectorAll("tbody tr").forEach(tr => [...tr.children].forEach((cell, i) => {
    if (cell.tagName === "TD" && heads[i]) cell.dataset.label = heads[i];
    if (cell.tagName === "TH" && heads[i] && i > 0) cell.dataset.label = heads[i];
  }));
  table.classList.add("cards-ready");
});
