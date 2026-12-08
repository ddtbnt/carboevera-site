/* The system print dialog owns physical page ranges, printer selection and Save as PDF. */
(() => {
  const button = document.getElementById("printReader");
  const dialog = document.getElementById("printReaderDialog");
  if (!button || !dialog || typeof window.print !== "function") return;
  button.hidden = false;
  button.addEventListener("click", () => {
    if (typeof dialog.showModal === "function") dialog.showModal();
    else window.print();
  });
  dialog.querySelector("[data-print-confirm]").addEventListener("click", () => {
    dialog.close();
    window.print();
  });
})();
