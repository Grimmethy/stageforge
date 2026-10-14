'use strict';

// StageForge dashboard tab (manifest-driven, docs/PLUGIN_API.md in agent-manager). plugins.json entry:
//
//   "tab": { "key": "stageforge", "label": "🎭 StageForge", "kind": "script",
//            "script": "ui/stageforge-tab.js", "group": "Forges" }
//
// No `replaces`: there is no hardcoded core tab of this name. Asks core to lazy-start the local server
// (POST /api/plugins/stageforge/ensure-started), then embeds it as an iframe, reusing the element across
// the 5s dashboard re-render cycle.
registerPluginTabRenderer('stageforge', async function renderStageForgeTab() {
  const main = document.getElementById('main');
  const url = 'http://' + location.hostname + ':7444/';
  if (main.querySelector('iframe.stageforge-frame') || main.querySelector('[data-stageforge-starting]')) return;
  main.innerHTML = '<div data-stageforge-starting style="padding:16px;color:var(--muted,#9a9aa2)">Starting the StageForge server...</div>';
  let ok = false, why = '';
  try {
    const r = await fetch('/api/plugins/stageforge/ensure-started', { method: 'POST' });
    const j = await r.json().catch(() => ({}));
    ok = r.ok && j.healthy !== false; why = r.ok ? 'the server did not become healthy in time' : (j.error || r.status);
  } catch (e) { why = String(e); }
  if (!ok) {
    main.innerHTML = `<div style="padding:16px"><strong>StageForge server did not start</strong><p>${escapeAttr(String(why))}</p><p>Start it by hand: <code>cd /media/model-cache/github/stageforge &amp;&amp; ./run.sh</code></p></div>`;
    return;
  }
  main.innerHTML = `<iframe class="viz stageforge-frame" src="${escapeAttr(url)}" style="width:100%;height:calc(100vh - 120px);border:2px solid var(--border);border-radius:8px"></iframe>`;
});
