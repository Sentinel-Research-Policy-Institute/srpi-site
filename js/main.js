// SRPI site — shared behaviors

document.addEventListener('DOMContentLoaded', function () {
  // Mobile nav toggle
  var toggle = document.querySelector('.srpi-mobile-toggle');
  var close = document.querySelector('.srpi-mobile-close');
  if (toggle) {
    toggle.addEventListener('click', function () {
      document.body.classList.add('nav-open');
    });
  }
  if (close) {
    close.addEventListener('click', function () {
      document.body.classList.remove('nav-open');
    });
  }
});

// Generic expandable bio / abstract / proposal toggle
// Usage: onclick="srpiToggle('target-id', this, {open:'Label', closed:'Label'})"
function srpiToggle(targetId, btn, labels) {
  var el = document.getElementById(targetId);
  if (!el) return;
  var isOpen = el.classList.contains('visible');
  el.classList.toggle('visible', !isOpen);
  btn.classList.toggle('open', !isOpen);
  if (labels) {
    btn.textContent = isOpen ? labels.closed : labels.open;
  }
}
