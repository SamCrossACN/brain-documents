/* Solution Hub: small, dependency-free interactivity. No server, no storage beyond sessionStorage for the view. */
(function () {
  var body = document.body;

  // ---- view toggle (current vs target) -------------------------------------------------
  function setView(v) {
    body.classList.remove('view-current', 'view-future');
    body.classList.add('view-' + v);
    try { sessionStorage.setItem('hubView', v); } catch (e) {}
    document.querySelectorAll('[data-view-btn]').forEach(function (b) { b.classList.toggle('on', b.dataset.viewBtn === v); });
    document.querySelectorAll('[data-view-note]').forEach(function (n) { n.style.display = n.dataset.viewNote === v ? '' : 'none'; });
  }
  var defView = body.dataset.defaultView || 'future';
  var stored = null;
  try { stored = sessionStorage.getItem('hubView'); } catch (e) {}
  setView(body.dataset.lockView ? defView : (stored || defView));
  document.querySelectorAll('[data-view-btn]').forEach(function (b) { b.addEventListener('click', function () { setView(b.dataset.viewBtn); }); });

  // ---- tooltip + hover highlight -------------------------------------------------------
  var tip = document.getElementById('tip');
  var STATUS = { out_of_scope: 'Out of scope', future: 'Future', new: 'New', modify: 'Modify', no_modification: 'No modification', decommission: 'Decommission' };
  document.querySelectorAll('svg.diagram').forEach(function (svg) {
    var nodes = svg.querySelectorAll('.node'), edges = svg.querySelectorAll('.edge');
    function visible(e) { return getComputedStyle(e).display !== 'none'; }
    function hover(id) {
      var related = { }; related[id] = 1;
      edges.forEach(function (e) {
        var on = visible(e) && (e.dataset.from === id || e.dataset.to === id);
        e.classList.toggle('hl', on);
        if (on) { related[e.dataset.from] = 1; related[e.dataset.to] = 1; }
      });
      // group endpoints: highlight all members
      nodes.forEach(function (n) { if (related[n.dataset.group]) related[n.dataset.id] = 1; });
      nodes.forEach(function (n) { n.classList.toggle('hl', !!related[n.dataset.id]); });
      svg.classList.add('hovering');
    }
    function clear() { svg.classList.remove('hovering'); nodes.forEach(function (n) { n.classList.remove('hl'); }); edges.forEach(function (e) { e.classList.remove('hl'); }); if (tip) tip.style.display = 'none'; }
    nodes.forEach(function (n) {
      n.addEventListener('mouseenter', function () { hover(n.dataset.id); });
      n.addEventListener('focus', function () { hover(n.dataset.id); });
      n.addEventListener('mouseleave', clear); n.addEventListener('blur', clear);
      n.addEventListener('mousemove', function (ev) {
        if (!tip) return;
        tip.innerHTML = '<b>' + n.dataset.name + '</b><span>' + STATUS[n.dataset.status] + ' · ' + n.dataset.ownerName + '</span><br><span>Click for detail</span>';
        tip.style.display = 'block';
        tip.style.left = Math.min(ev.clientX + 14, window.innerWidth - 320) + 'px'; tip.style.top = (ev.clientY + 16) + 'px';
      });
    });
    edges.forEach(function (e) {
      e.addEventListener('mouseenter', function () {
        svg.classList.add('hovering'); e.classList.add('hl');
        nodes.forEach(function (n) { n.classList.toggle('hl', n.dataset.id === e.dataset.from || n.dataset.id === e.dataset.to || n.dataset.group === e.dataset.from || n.dataset.group === e.dataset.to); });
      });
      e.addEventListener('mouseleave', clear);
    });
  });

  // ---- label toggle, fit toggle --------------------------------------------------------
  var lbl = document.getElementById('toggleLabels');
  if (lbl) lbl.addEventListener('change', function () { document.querySelectorAll('svg.diagram').forEach(function (s) { s.classList.toggle('nolabels', !lbl.checked); }); });
  var fit = document.getElementById('toggleFit');
  if (fit) fit.addEventListener('change', function () { document.querySelectorAll('.diagram-scroll').forEach(function (s) { s.classList.toggle('fit', fit.checked); }); });

  // ---- overview filters ----------------------------------------------------------------
  var svg = document.querySelector('svg.diagram');
  var fOwner = document.getElementById('fOwner'), fWs = document.getElementById('fWs'), fStatus = document.getElementById('fStatus'), fText = document.getElementById('fText');
  function applyFilters() {
    if (!svg || !fOwner) return;
    var o = fOwner.value, w = fWs.value, s = fStatus.value, t = (fText.value || '').toLowerCase().trim();
    var any = o || w || s || t, keep = {};
    svg.querySelectorAll('.node').forEach(function (n) {
      var ok = true;
      if (o) ok = ok && (o === 'tbc' ? n.dataset.owner === 'tbc' : (n.dataset.owner === o || (' ' + n.dataset.support + ' ').indexOf(' ' + o + ' ') >= 0));
      if (w) ok = ok && (' ' + n.dataset.ws + ' ').indexOf(' ' + w + ' ') >= 0;
      if (s) ok = ok && n.dataset.status === s;
      if (t) ok = ok && n.dataset.name.toLowerCase().indexOf(t) >= 0;
      n.classList.toggle('fout', any && !ok);
      if (ok) keep[n.dataset.id] = 1;
    });
    svg.querySelectorAll('.edge').forEach(function (e) { e.classList.toggle('fout', any && !(keep[e.dataset.from] || keep[e.dataset.to])); });
    var c = document.getElementById('filterCount'); if (c) c.textContent = any ? Object.keys(keep).length + ' components match' : '';
  }
  [fOwner, fWs, fStatus].forEach(function (f) { if (f) f.addEventListener('change', applyFilters); });
  if (fText) fText.addEventListener('input', applyFilters);
  var reset = document.getElementById('fReset');
  if (reset) reset.addEventListener('click', function () { fOwner.value = fWs.value = fStatus.value = fText.value = ''; applyFilters(); });
  // allow deep links like index.html?owner=data_team
  var qs = new URLSearchParams(location.search);
  if (fOwner && qs.get('owner')) { fOwner.value = qs.get('owner'); }
  if (fWs && qs.get('ws')) { fWs.value = qs.get('ws'); }
  if (fStatus && qs.get('status')) { fStatus.value = qs.get('status'); }
  applyFilters();

  // ---- generic table filter ------------------------------------------------------------
  document.querySelectorAll('[data-filter-table]').forEach(function (box) {
    var table = document.querySelector(box.dataset.filterTable);
    if (!table) return;
    function run() {
      var text = (box.querySelector('input[type=search]') || { value: '' }).value.toLowerCase();
      var sel = {};
      box.querySelectorAll('select[data-col]').forEach(function (s) { if (s.value) sel[s.dataset.col] = s.value; });
      table.querySelectorAll('tbody tr').forEach(function (tr) {
        var ok = !text || tr.textContent.toLowerCase().indexOf(text) >= 0;
        Object.keys(sel).forEach(function (k) { var v = (tr.dataset[k] || '').split(' '); if (v.indexOf(sel[k]) < 0) ok = false; });
        tr.classList.toggle('hidden', !ok);
      });
    }
    box.querySelectorAll('input,select').forEach(function (i) { i.addEventListener('input', run); i.addEventListener('change', run); });
    run();
  });

  // ---- site search -----------------------------------------------------------------------
  var si = document.getElementById('siteSearch'), sr = document.getElementById('searchResults');
  if (si && window.SEARCH_INDEX) {
    si.addEventListener('input', function () {
      var q = si.value.toLowerCase().trim();
      if (q.length < 2) { sr.style.display = 'none'; return; }
      var hits = window.SEARCH_INDEX.filter(function (x) { return x.t.toLowerCase().indexOf(q) >= 0 || x.k.toLowerCase().indexOf(q) >= 0; }).slice(0, 12);
      sr.innerHTML = hits.length ? hits.map(function (h) { return '<a href="' + window.SITE_ROOT + h.u + '">' + h.t + '<small>' + h.c + '</small></a>'; }).join('') : '<a>No matches</a>';
      sr.style.display = 'block';
    });
    document.addEventListener('click', function (e) { if (!sr.contains(e.target) && e.target !== si) sr.style.display = 'none'; });
  }
})();
