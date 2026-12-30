(function () {
  var $ = function (s, r) { return (r || document).querySelector(s); }, $$ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };

  /* ---- product list: filters, sort, show more ---- */
  var list = $('.hd-list');
  if (list) {
    var grid = $('.hd-grid', list), cards = $$('.hd-p', grid), side = $('.hd-side'), opener = $('.hd-side__open'), boxes = $$('[data-k]', side), sort = $('.hd-sort select', list), more = $('.hd-more', list), chips = $('.hd-chips', list), STEP = 24, max = STEP;
    var draw = function () {
      var on = {}, n = 0;
      boxes.forEach(function (b) { if (b.checked) (on[b.dataset.k] = on[b.dataset.k] || []).push(b.value); });
      cards.forEach(function (c) {
        var ok = Object.keys(on).every(function (k) { var have = c.dataset[k].split('|'); return on[k].some(function (v) { return have.indexOf(v) > -1; }); });
        c.hidden = !ok || ++n > max;
      });
      $('.hd-count b', list).textContent = n; more.hidden = n <= max; $('.hd-none', list).hidden = n > 0;
      chips.textContent = '';
      boxes.filter(function (b) { return b.checked; }).forEach(function (b) {
        var x = document.createElement('button'); x.type = 'button'; x.textContent = b.value + '  ✕'; x.setAttribute('aria-label', 'Remove filter ' + b.value);
        x.onclick = function () { b.checked = false; redraw(); }; chips.appendChild(x);
      });
    };
    var redraw = function () { max = STEP; draw(); };
    var show = function () { redraw(); list.scrollIntoView(); };
    boxes.forEach(function (b) { b.onchange = show; });
    more.onclick = function () { max += STEP; draw(); };
    sort.onchange = function () {
      var o = cards.slice(), d = sort.value === 'za' ? -1 : 1;
      if (sort.value) o.sort(function (a, b) { return d * a.dataset.n.localeCompare(b.dataset.n, 'en', { numeric: true }); });
      else o = order.slice();
      o.forEach(function (c) { grid.appendChild(c); }); cards = o; redraw();
    };
    var order = cards.slice();
    /* phones: the rail becomes a drawer */
    var drawer = function (on) { side.classList.toggle('is-open', on); opener.setAttribute('aria-expanded', on); (on ? $('.hd-side__close', side) : opener).focus(); };
    opener.onclick = function () { drawer(true); };
    $('.hd-side__close', side).onclick = function () { drawer(false); };
    document.addEventListener('keydown', function (ev) { if (ev.key === 'Escape' && side.classList.contains('is-open')) drawer(false); });
    /* keep the rail just under the sticky header */
    var head = $('header'), top = function () { document.documentElement.style.setProperty('--top', Math.round(head.getBoundingClientRect().height + 14) + 'px'); };
    addEventListener('resize', top); top();
    document.addEventListener('click', function (ev) {
      var a = ev.target.closest('[data-set]');
      if (a) {
        var i = a.dataset.set.indexOf(':'), k = a.dataset.set.slice(0, i), v = a.dataset.set.slice(i + 1);
        boxes.forEach(function (b) { b.checked = b.dataset.k === k && b.value === v; }); redraw();
      }
      if (side.classList.contains('is-open') && !side.contains(ev.target) && !opener.contains(ev.target)) drawer(false);
    });
    draw();
  }

  /* ---- carousels with 1/2 pager ---- */
  $$('[data-car]').forEach(function (car) {
    var row = $('.hd-row', car), b = $$('.hd-pager button', car), out = $('.hd-pager span', car);
    var upd = function () {
      var w = row.clientWidth, g = parseFloat(getComputedStyle(row).columnGap) || 0, pages = Math.max(1, Math.ceil((row.scrollWidth + g - 20) / (w + g))), end = row.scrollLeft >= row.scrollWidth - w - 4, at = end ? pages : Math.min(pages, Math.round(row.scrollLeft / (w + g)) + 1);
      out.textContent = at + '/' + pages; b[0].parentNode.hidden = pages < 2; car.style.setProperty('--w', 100 / pages + '%'); car.style.setProperty('--x', pages > 1 ? (at - 1) / (pages - 1) * 100 + '%' : 0); b[0].disabled = row.scrollLeft < 4; b[1].disabled = end;
    };
    b.forEach(function (x, i) { x.onclick = function () { row.scrollBy({ left: (i ? 1 : -1) * row.clientWidth, behavior: 'smooth' }); }; });
    row.addEventListener('scroll', function () { requestAnimationFrame(upd); }, { passive: true }); addEventListener('resize', upd); upd();
  });

  /* ---- slitters video loads only when its tab opens ---- */
  window.jQuery && jQuery('[data-toggle="pill"]').on('shown.bs.tab', function () { var f = $('.tab-pane.active iframe[data-src]'); if (f) { f.src = f.dataset.src; f.removeAttribute('data-src'); } });

  /* ---- quote popup: prefill the part, then validate ---- */
  document.addEventListener('click', function (ev) {
    var a = ev.target.closest('[data-target="#requestModal"]'); if (!a) return;
    var m = $('#requestModal');
    $('[name="your-part"]', m).value = a.dataset.part || '';
    $('[name="your-details"]', m).value = a.dataset.item ? 'I would like a quote for: ' + a.dataset.item : '';
    $('[name="your-product"]', m).value = a.dataset.item ? a.dataset.prod || 'Other Products or Services' : '';
  }, true);
  $$('.g-recaptcha').forEach(function (r) { r.className = 'hd-cap'; r.textContent = 'reCAPTCHA appears here on lagrinding.com'; });
  /* shortcut: preview does not send anything, connect to Contact Form 7 (ids 579 / 580) when this moves to lagrinding.com */
  $$('.wpcf7-form').forEach(function (f) {
    f.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var bad = $$('[aria-required="true"]', f).filter(function (i) { var no = !i.value.trim() || (i.type === 'email' && !i.validity.valid); i.classList.toggle('hd-bad', no); i.setAttribute('aria-invalid', no); return no; });
      var msg = $('.hd-sent', f) || f.appendChild(Object.assign(document.createElement('p'), { className: 'hd-sent' }));
      msg.setAttribute('role', 'alert');
      msg.textContent = bad.length ? 'Please fill in the highlighted fields.' : 'This is a preview site, so your request was not sent. Call 818-846-9134 (CA), 623-780-9134 (AZ) or 702-835-9099 (NV).';
      if (bad[0]) bad[0].focus();
    });
  });
})();
