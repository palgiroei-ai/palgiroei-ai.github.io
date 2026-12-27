/* Site menu. <dialog> gives the focus handling and Escape for free. */
(function () {
  var menu = document.getElementById('site-menu'), btn = document.querySelector('.menu-btn');
  if (!menu || !btn || !menu.showModal) return;
  btn.addEventListener('click', function () { menu.showModal(); });
  menu.addEventListener('click', function (e) {
    if (e.target === menu || e.target.closest('.menu__close')) menu.close();   // outside the panel, or the X
    else if (e.target.closest('a')) menu.close();
  });
  var here = location.pathname.replace(/index\.html$/, '');
  menu.querySelectorAll('.menu__main a').forEach(function (a) {
    var to = a.getAttribute('href');
    if (to === here) a.setAttribute('aria-current', 'page');
    else if (to !== '/' && to !== '/en/' && here.indexOf(to) === 0) a.setAttribute('aria-current', 'true');
  });
})();
