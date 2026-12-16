// Run in a logged-in lalehstore.com tab (built-in browser). Applies plan.json:
// content edits (each find must occur exactly once in content.raw, else the whole post is skipped)
// and Rank Math meta (title / description / focus keywords). Returns a JSON report.
// Usage: window.__PLAN = <plan.json>; then paste this file; result in window.__applyReport.
(async () => {
  const plan = window.__PLAN;
  const n = (await (await fetch('/wp-admin/admin-ajax.php?action=rest-nonce')).text()).trim();
  const H = { 'X-WP-Nonce': n, 'Content-Type': 'application/json' };
  const rep = { content: {}, meta: {} };
  if (n.length < 5) { window.__applyReport = JSON.stringify({ error: 'logged out' }); return; }
  for (const [id, list] of Object.entries(plan.edits)) {
    const raw = (await (await fetch(`/wp-json/wp/v2/posts/${id}?context=edit&_fields=content`, { headers: H })).json()).content.raw;
    const bad = list.filter(([a]) => raw.split(a).length !== 2).map(([a]) => a.slice(0, 60));
    if (bad.length) { rep.content[id] = { skipped: bad }; continue; }
    let nr = raw; for (const [a, b] of list) nr = nr.replace(a, b);
    const r = await fetch(`/wp-json/wp/v2/posts/${id}`, { method: 'POST', headers: H, body: JSON.stringify({ content: nr }) });
    const after = (await (await fetch(`/wp-json/wp/v2/posts/${id}?context=edit&_fields=content`, { headers: H })).json()).content.raw;
    rep.content[id] = { status: r.status, edits: list.length, verified: after === nr, before: raw.length, after: after.length };
  }
  for (const [id, m] of Object.entries(plan.meta)) {
    const meta = {};
    if (m.t) meta.rank_math_title = m.t;
    if (m.d) meta.rank_math_description = m.d;
    if (m.k) meta.rank_math_focus_keyword = m.k;
    const r = await fetch('/wp-json/rankmath/v1/updateMeta', { method: 'POST', headers: H, body: JSON.stringify({ objectType: 'post', objectID: +id, meta }) });
    rep.meta[id] = r.status;
  }
  window.__applyReport = JSON.stringify(rep);
})();
