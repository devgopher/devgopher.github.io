// Search/filter for the ShortP2P security report cards on the section index.
(function () {
  var root = document.querySelector("[data-report-filter]");
  if (!root) return;

  var input = document.getElementById("security-search");
  var empty = root.querySelector(".report-empty");
  var status = document.querySelector("[data-report-count]");
  var items = root.querySelectorAll(".report-item");
  var groupHeadings = root.querySelectorAll(".report-group-heading");
  var totalTemplate = root.getAttribute("data-status-total") || "Total materials: %total%";
  var foundTemplate = root.getAttribute("data-status-found") || "Found: %shown% of %total%";
  if (!input || !items.length) return;

  function norm(s) {
    return (s || "").toLowerCase().replace(/\s+/g, " ").trim();
  }

  function apply() {
    var q = norm(input.value);
    var shown = 0;
    var shownFindings = 0;

    for (var i = 0; i < items.length; i++) {
      var el = items[i];
      var hay = norm((el.getAttribute("data-search") || "") + " " + (el.textContent || ""));
      var match = !q || hay.indexOf(q) !== -1;
      el.hidden = !match;

      if (el.tagName === "DETAILS") {
        el.open = !!q && match;
      }

      if (match) {
        shown++;
        if (el.classList.contains("report-finding")) shownFindings++;
      }
    }

    for (var j = 0; j < groupHeadings.length; j++) {
      groupHeadings[j].hidden = shownFindings === 0;
    }

    if (empty) empty.hidden = shown !== 0;
    if (status) {
      status.textContent = (q ? foundTemplate : totalTemplate)
        .replace("%shown%", shown)
        .replace("%total%", items.length);
    }
  }

  input.addEventListener("input", apply);
  input.addEventListener("search", apply);
  apply();
})();
