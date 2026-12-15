(function () {
  'use strict';
  var dialog = document.getElementById('bnb-application');
  var inlineCalendar = document.getElementById('book-call');
  if (!dialog && !inlineCalendar) return;
  var opener;
  var bodyOverflow;
  function open(event) {
    if (event.defaultPrevented || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    if (dialog && !dialog.showModal) return;
    event.preventDefault();
    event.stopPropagation();
    var nav = document.getElementById('site-nav');
    var toggle = document.querySelector('.menu-toggle');
    if (nav && nav.dataset.open === 'true') {
      nav.dataset.open = 'false';
      if (toggle) toggle.setAttribute('aria-expanded', 'false');
      document.body.style.overflow = '';
    }
    if (!dialog) {
      inlineCalendar.querySelector('.booking-shell').scrollIntoView();
      return;
    }
    opener = event.currentTarget;
    bodyOverflow = document.body.style.overflow;
    document.body.style.overflow = 'hidden';
    dialog.showModal();
  }
  document.querySelectorAll('a[href]').forEach(function (link) {
    var url = new URL(link.href, window.location.href);
    if (url.origin !== window.location.origin || !/^\/apply\/?$/.test(url.pathname) || dialog?.contains(link)) return;
    if (dialog) {
      link.setAttribute('aria-haspopup', 'dialog');
      link.setAttribute('aria-controls', dialog.id);
    }
    link.addEventListener('click', open);
  });
  if (!dialog) return;
  dialog.querySelector('.bnb-close').addEventListener('click', function () { dialog.close(); });
  dialog.addEventListener('click', function (event) {
    if (event.target !== dialog) return;
    var bounds = dialog.getBoundingClientRect();
    if (event.clientX < bounds.left || event.clientX > bounds.right || event.clientY < bounds.top || event.clientY > bounds.bottom) dialog.close();
  });
  dialog.addEventListener('close', function () {
    document.body.style.overflow = bodyOverflow || '';
    if (opener) opener.focus();
  });
})();
