// The reads this site shares with other agent sites, loaded by
// bridge/action-bridge.html. Everything shared here returns only what
// the public page itself shows (IDO's taxonomy and its approval
// policy), so reads are shared with every caller origin ("*").
// No write is shared, and there is nothing to write to: IDO's
// approvals belong to a human in IDO's own email flow, never to a
// website.
import { App } from "../app.js";

export const SHARED_READS = {
  callerOrigins: ["*"],
  actions: {
    get_taxonomy: {
      description:
        "IDO's 16-type incident taxonomy (category names and plain-language meanings).",
      execute: () => App.page.getTaxonomy(),
    },
    get_approval_policy: {
      description:
        "IDO's human-approval machinery: the email gates, Track A / Track B, the policy check, and the learning loop.",
      execute: () => App.page.getApprovalPolicy(),
    },
  },
};
