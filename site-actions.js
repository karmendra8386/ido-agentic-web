// Registers this website's operations with the agent runtime.
// agent-manifest.json loads this module through "actions.module". Only
// the names in "actions.agentTools" become model tools, called
// "website_" plus the action name. Every action here is a READ over
// the published description and recorded runs the page itself shows:
// this site has no write or irreversible actions, because it is a
// description of IDO, not a control surface for it — IDO's approvals
// happen only in IDO's own email flow, with a human.
import { App } from "./app.js";

class SiteActions {
  static registerActions(actions) {
    actions.register(SiteActions.taxonomyAction());
    actions.register(SiteActions.walkthroughAction());
    actions.register(SiteActions.approvalPolicyAction());
    actions.register(SiteActions.systemStateAction());
  }

  static taxonomyAction() {
    return {
      name: "get_taxonomy",
      description:
        "Read IDO's 16-type incident taxonomy: every category name with its plain-language meaning, and the note on which patterns are library-taught rather than built in. Call it before listing or describing incident types.",
      effect: "read",
      inputSchema: { type: "object", properties: {}, additionalProperties: false },
      execute: () => App.page.getTaxonomy(),
    };
  }

  static walkthroughAction() {
    return {
      name: "get_incident_walkthrough",
      description:
        "Read one recorded end-to-end incident run, step by step: detection, the notification emails, classification, the isolated-clone fix and its test, the human's approval, and the apply. Track A is a known issue (bad_data) with one final confirmation gate; Track B is an unknown issue (data_quality) with two gates. With no track it returns Track A. These are recorded runs from IDO's demo capture on AWS's official local emulator (2026-11-13) — the same code that now runs live on AWS — not live incidents.",
      effect: "read",
      inputSchema: {
        type: "object",
        additionalProperties: false,
        properties: {
          track: {
            type: "string",
            enum: ["A", "B"],
            description: "Which recorded run to read: A (known issue) or B (unknown issue).",
          },
        },
      },
      execute: (args) => App.page.getWalkthrough(args.track),
    };
  }

  static approvalPolicyAction() {
    return {
      name: "get_approval_policy",
      description:
        "Read IDO's human-approval machinery: the email approval flow and the code-level policy check, the Track A and Track B gate structures, the isolated-clone rule, the human-approved learning loop, and this website's own boundary (it cannot approve anything). Call it before answering anything about approval, applying fixes, or what this site cannot do.",
      effect: "read",
      inputSchema: { type: "object", properties: {}, additionalProperties: false },
      execute: () => App.page.getApprovalPolicy(),
    };
  }

  static systemStateAction() {
    return {
      name: "get_system_state",
      description:
        "Read the deployed system as IDO published it: what it does, the live AWS deployment (ido-pipeline, ido-apply, ido-approval-gateway), the EventBridge -> SQS intake, the Bedrock model and Strands Agents, the ten AWS services, and the published verification numbers with their limits. Call it before answering anything about deployment, architecture or test counts.",
      effect: "read",
      inputSchema: { type: "object", properties: {}, additionalProperties: false },
      execute: () => App.page.getSystemState(),
    };
  }
}

// The runtime calls the module's registerActions export.
export const registerActions = SiteActions.registerActions;
