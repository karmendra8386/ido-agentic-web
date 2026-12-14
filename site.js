// Boots the assistant on this page. The page (system summary, taxonomy,
// walkthroughs, policy card) works without it: if boot fails, the
// status line says so and the page is left alone.
import { boot } from "./runtime/ido-runtime.js";

const GREETING =
  "Ask about IDO — the kinds of ETL failures it classifies, the two " +
  "recorded incidents step by step, how its human approval gates work, " +
  "or how the deployed system on AWS is put together. " +
  "The chat needs your own model key (⚙ AI model settings); the key stays " +
  "in your browser and goes only to your provider.";

const status = document.querySelector("#assistant-status");

boot("#agent-app", {
  originUrl: new URL(".", document.baseURI).href,
  greeting: GREETING,
  // This site registers no irreversible actions, so this dialog is the
  // generic guard the runtime would use if one were ever added: it
  // shows the action and its arguments and lets the visitor decide.
  confirmAction: ({ action, arguments: args }) =>
    new Promise((resolve) => {
      const dialog = document.createElement("dialog");
      dialog.className = "assistant-review";
      dialog.innerHTML = `
        <h3>Confirm this action?</h3>
        <p><strong></strong></p>
        <pre></pre>
        <div>
          <button type="button" data-choice="yes">Run it</button>
          <button type="button" data-choice="no">Do not run it</button>
        </div>`;
      dialog.querySelector("strong").textContent = action.name;
      dialog.querySelector("pre").textContent = JSON.stringify(args, null, 2);
      dialog.querySelector('[data-choice="yes"]').addEventListener("click", () => {
        dialog.close();
        resolve(true);
      });
      dialog.querySelector('[data-choice="no"]').addEventListener("click", () => {
        dialog.close();
        resolve(false);
      });
      document.body.appendChild(dialog);
      dialog.showModal();
    }),
}).catch((err) => {
  console.error("assistant failed to boot", err);
  if (status) {
    status.textContent =
      "The assistant could not start (" + err.message + "). The system summary, taxonomy and recorded walkthroughs above still work.";
  }
});
