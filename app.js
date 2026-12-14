// Page logic for the IDO site. The manual explorer UI and the
// assistant's website_* actions read through the same App.page
// methods, over one data file: data/incidents.json, which is built
// from IDO's published taxonomy and recorded demo-capture runs
// (tools/build_data.py).

export class App {
  static page = {
    _data: null,

    async load() {
      if (!this._data) {
        const response = await fetch(new URL("data/incidents.json", document.baseURI));
        if (!response.ok) throw new Error("site data could not be loaded");
        this._data = await response.json();
      }
      return this._data;
    },

    async getTaxonomy() {
      const data = await this.load();
      return { count: data.taxonomy.length, types: data.taxonomy, source: data.taxonomy_source };
    },

    async getWalkthrough(track) {
      const data = await this.load();
      const walk =
        data.walkthroughs.find((w) => w.track === track) || data.walkthroughs[0];
      if (!walk) return { ok: false, reason: "no incident walkthrough is recorded on this site" };
      return { ...walk, capture_note: data.walkthrough_source };
    },

    async getApprovalPolicy() {
      const data = await this.load();
      return data.policy;
    },

    async getSystemState() {
      const data = await this.load();
      return data.system;
    },
  };
}

function esc(text) {
  return String(text ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

async function renderExplorer() {
  const root = document.querySelector("#explorer");
  if (!root) return;
  const data = await App.page.load();

  const taxonomyRows = data.taxonomy
    .map(
      (t) => `<tr><td><code>${esc(t.name)}</code></td><td>${esc(t.label)}</td><td>${esc(t.description)}</td></tr>`,
    )
    .join("");

  const walkSections = data.walkthroughs
    .map((w) => {
      const steps = w.steps
        .map(
          (s) => `<li><strong>${esc(s.title)}</strong><br>${esc(s.detail)}</li>`,
        )
        .join("");
      return `
      <section class="card">
        <h3>Track ${esc(w.track)} — ${esc(w.scenario)}</h3>
        <p class="meta">Incident ${esc(w.incident_id)} · token ${esc(w.subject_token)} · recorded run, ${w.steps.length} steps</p>
        <ol class="steps">${steps}</ol>
      </section>`;
    })
    .join("");

  root.innerHTML = `
    <section class="card">
      <h3>The system, as deployed</h3>
      <p>${esc(data.system.what_it_does)}</p>
      <dl>
        <dt>Deployment</dt><dd>${esc(data.system.deployment)}</dd>
        <dt>Intake</dt><dd>${esc(data.system.intake)}</dd>
        <dt>Model</dt><dd>${esc(data.system.model)}</dd>
        <dt>Built with</dt><dd>${esc(data.system.aws_services.join(", "))} — ten AWS services in total.</dd>
        <dt>Verification, as published</dt><dd>${esc(data.system.verification)}</dd>
      </dl>
    </section>
    <section class="card">
      <h3>The 16-type incident taxonomy</h3>
      <table>
        <thead><tr><th>Category</th><th>Type</th><th>What it means</th></tr></thead>
        <tbody>${taxonomyRows}</tbody>
      </table>
      <p class="meta">${esc(data.taxonomy_source)}</p>
    </section>
    ${walkSections}
    <section class="card" id="policy-card">
      <h3>Where the human sits</h3>
      <dl>
        <dt>Approval gate</dt><dd>${esc(data.policy.approval_gate)}</dd>
        <dt>Two tracks</dt><dd>${esc(data.policy.tracks)}</dd>
        <dt>Isolation</dt><dd>${esc(data.policy.isolation)}</dd>
        <dt>Learning loop</dt><dd>${esc(data.policy.learning_loop)}</dd>
        <dt>This website</dt><dd>${esc(data.policy.site_boundary)}</dd>
      </dl>
    </section>`;
}

if (document.querySelector("#explorer")) {
  renderExplorer().catch((err) => {
    const root = document.querySelector("#explorer");
    root.innerHTML = `<p class="error">The site data could not be loaded (${esc(err.message)}). IDO's Devpost page holds the same description.</p>`;
  });
}
