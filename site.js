/* All text and links work without scripting. */
(() => {
  const dialog = document.getElementById('figure-dialog');
  if (dialog && typeof dialog.showModal === 'function') {
    const diagram = document.getElementById('diagram');
    document.querySelectorAll('[data-figure]').forEach(link => {
      link.addEventListener('click', event => {
        if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
        event.preventDefault();
        document.getElementById('fig-caption').textContent = link.dataset.title;
        document.getElementById('source').href = link.dataset.source;
        const original = document.getElementById('full-image');
        if (original) original.href = link.href;
        diagram.alt = link.dataset.alt;
        diagram.src = link.href;
        dialog.showModal();
      });
    });
    dialog.addEventListener('click', e => {
      if (e.target !== dialog) return;
      const r = dialog.getBoundingClientRect();
      if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) dialog.close();
    });
  }
  const language = document.querySelector('.language');
  const form = document.getElementById('filters');
  const params = new URLSearchParams(location.search);
  const validYear = /^\d{4}$/.test(params.get('year'));
  if (!form) {
    if (validYear) {
      const dest = document.querySelector('.more').href;
      location.replace(dest + '?year=' + params.get('year'));
    }
    return;
  }
  const query = form.querySelector('input');
  const year = form.querySelector('select');
  const message = document.getElementById('count');
  const zh = document.documentElement.lang === 'zh-CN';
  const normalize = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  const records = Array.from(document.querySelectorAll('.year'), group => ({
    group,
    papers: Array.from(group.querySelectorAll('li'), el => ({el, text: normalize(el.textContent)}))
  }));
  if (validYear && Array.from(year.options).some(o => o.value === params.get('year'))) year.value = params.get('year');
  query.value = params.get('q') || '';
  function update(sync) {
    const keywords = normalize(query.value).trim().split(/\s+/);
    let count = 0;
    for (const {group,papers} of records) {
      const prev = count;
      for (const {el,text} of papers) {
        el.hidden = !!(year.value && year.value !== group.dataset.year) || !keywords.every(word => text.includes(word));
        if (!el.hidden) count++;
      }
      group.hidden = prev === count;
    }
    message.textContent = count ? (zh ? '共 ' + count + ' 条记录' : count + (count === 1 ? ' result' : ' results')) :
      (zh ? '没有匹配项，请更换关键词或重置筛选。' : 'No matches. Try another term or reset the filters.');
    const current = new URLSearchParams();
    if (year.value) current.set('year', year.value);
    if (query.value.trim()) current.set('q',query.value.trim());
    const suffix = current.toString() ? '?' + current : '';
    language.href = language.getAttribute('href').split('?')[0] + suffix;
    if (sync && location.protocol !== 'file:') history.replaceState(null,'',location.pathname + suffix);
  }
  query.addEventListener('input',() => update(true));
  year.addEventListener('change',() => update(true));
  document.getElementById('clear').addEventListener('click',() => {
    query.value = year.value = '';
    update(true);
    query.focus();
  });
  update(false);
  form.hidden = false;
})();
