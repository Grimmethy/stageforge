'use strict';
// StageForge stub page: shows the role, contract, deps, risks and the backlog (Docs/BACKLOG.md). The 3D stage comes later.
const $ = id => document.getElementById(id);
const esc = s => String(s).replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
(async () => {
  try {
    const c = await (await fetch('/api/stageforge/config')).json();
    for (const k of ['tagline', 'role', 'consumes', 'consumed_by']) $(k).textContent = c[k] || '';
    $('deps').innerHTML = (c.deps || []).map(x => `<li>${esc(x)}</li>`).join('');
    $('risks').innerHTML = (c.risks || []).map(x => `<li>${esc(x)}</li>`).join('');
    $('routes').innerHTML = (c.routes || []).map(r => `<tr><td><code>${esc(r.method)} ${esc(r.path)}</code></td><td>${esc(r.desc)}</td></tr>`).join('');
    const b = await (await fetch('/api/backlog')).json();
    $('backlog').innerHTML = b.map(s => `<h4>${esc(s.section)}</h4><ul>${s.items.map(i => `<li>${i.done ? '✅' : '⬜'} ${esc(i.text)}</li>`).join('')}</ul>`).join('');
  } catch (e) { $('msg').textContent = String(e); }
})();
