(function () {
  'use strict';

  // Auto-close mobile navbar after selecting a menu item.
  var navLinks = document.querySelectorAll('.navbar .nav-link');
  var navbarCollapse = document.querySelector('.navbar-collapse');

  if (navbarCollapse && navLinks.length) {
    navLinks.forEach(function (link) {
      link.addEventListener('click', function () {
        if (navbarCollapse.classList.contains('show')) {
          var bsCollapse = window.bootstrap && window.bootstrap.Collapse
            ? window.bootstrap.Collapse.getOrCreateInstance(navbarCollapse)
            : null;

          if (bsCollapse) {
            bsCollapse.hide();
          }
        }
      });
    });
  }
})();
