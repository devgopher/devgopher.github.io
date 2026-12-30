// Make wide report tables scrollable on narrow screens without losing table semantics.
(function () {
  var hintText = (document.body && document.body.getAttribute("data-table-hint")) || "Scroll the table horizontally →";
  var labelText = (document.body && document.body.getAttribute("data-table-label")) || "Table, scroll horizontally";
  var tables = document.querySelectorAll('.problems-body table');
  Array.prototype.forEach.call(tables, function (table) {
    if (table.parentElement && table.parentElement.classList.contains('problems-table-scroll')) {
      return;
    }
    var wrapper = document.createElement('div');
    wrapper.className = 'problems-table-scroll';
    wrapper.setAttribute('tabindex', '0');
    wrapper.setAttribute('role', 'region');
    wrapper.setAttribute('aria-label', labelText);
    var hint = document.createElement('p');
    hint.className = 'problems-table-hint';
    hint.setAttribute('aria-hidden', 'true');
    hint.textContent = hintText;
    table.parentNode.insertBefore(hint, table);
    table.parentNode.insertBefore(wrapper, table);
    wrapper.appendChild(table);
  });
})();
