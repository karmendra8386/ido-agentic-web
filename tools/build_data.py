#!/usr/bin/env python3
"""Build data/incidents.json from the committed sources in tools/.

Every fact on this website comes from a public or recorded IDO source:
- tools/taxonomy.json — the 16 values of IDO's classifier Category enum.
- tools/walkthroughs.json — two recorded end-to-end incident runs from
  IDO's own demo capture (AWS Emulator capture, 2026-11-13).
- The system and policy text below is taken from IDO's public Devpost
  page (devpost.com/software/intelligent-data-operations-ido) and IDO's
  README: live on AWS, Bedrock invoked at runtime, ten AWS services,
  the email approval flow, the test and scenario counts stated there.

Run from anywhere:  python3 tools/build_data.py
The output is committed; tests/test_web_agentic.py re-derives the key
facts from the sources in tools/ and fails if the committed file drifts.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def main():
    taxonomy = load(TOOLS / "taxonomy.json")
    walks = load(TOOLS / "walkthroughs.json")

    data = {
        "generated_from": (
            "tools/taxonomy.json (IDO's 16-type classifier taxonomy) and "
            "tools/walkthroughs.json (IDO's recorded demo-capture runs), "
            "plus system facts from IDO's public Devpost page. Rebuilt by "
            "tools/build_data.py; nothing on the site is simulated beyond "
            "what those sources themselves record."
        ),
        "system": {
            "name": "Intelligent Data Operations (IDO)",
            "what_it_does": (
                "IDO watches AWS Glue jobs and Lambda functions 24/7, "
                "classifies each failure against a 16-type taxonomy, and "
                "produces a safe, minimal code fix for the most common "
                "cases. Where a fix is uncertain or a schema change is "
                "involved, the agent stops and asks a human — and never "
                "applies an update by itself."
            ),
            "deployment": (
                "Live on real AWS: deployed Lambda functions ido-pipeline, "
                "ido-apply and ido-approval-gateway, with incidents tracked "
                "in DynamoDB and events delivered by EventBridge. The "
                "system runs live in the project's AWS account, with "
                "Bedrock invoked at runtime."
            ),
            "intake": (
                "Failures reach IDO through EventBridge -> SQS -> the "
                "ido-pipeline Lambda."
            ),
            "model": (
                "Claude Sonnet 4.5 on Amazon Bedrock, reached through "
                "Strands Agents. The agent is deterministic-first: local "
                "rules classify and fix known incidents, and the Bedrock "
                "model reasons about the messy cases the rules cannot "
                "settle."
            ),
            "aws_services": [
                "Amazon Bedrock",
                "AWS Glue",
                "AWS Lambda",
                "Amazon S3",
                "Amazon SQS",
                "Amazon SES",
                "Amazon CloudWatch",
                "AWS IAM",
                "Amazon DynamoDB",
                "Amazon EventBridge",
            ],
            "verification": (
                "As published on IDO's Devpost page: unit tests stand at "
                "71 passed / 23 skipped; the classifier scores 59/59 on "
                "its verification battery; 19 end-to-end scenarios run "
                "cleanly on the local backend, and more than 10 of the 19 "
                "already pass on real AWS, with verification of the "
                "remainder ongoing."
            ),
            "devpost": "https://devpost.com/software/intelligent-data-operations-ido",
        },
        "taxonomy": taxonomy["types"],
        "taxonomy_source": taxonomy["source"],
        "walkthroughs": walks["walkthroughs"],
        "walkthrough_source": walks["source"],
        "policy": {
            "approval_gate": (
                "IDO never applies an update by itself. A human approves "
                "every proceed step by email: the agent emails the support "
                "engineer, reads the reply on the same thread, and "
                "proceeds only on the human's direction (approve / reject "
                "/ changes), logged in the audit trail. A policy check in "
                "the code raises a violation if an apply is attempted "
                "without the required approval record on the incident."
            ),
            "tracks": (
                "Track A (known issue): failure notice, then a "
                "known-issue email; the agent builds and tests the fix in "
                "an isolated clone; a final confirmation email carrying "
                "the fix, the test results and the cost receipt is the "
                "last gate before apply. Track B (new or unknown issue): "
                "two gates — the human first approves the analysis and "
                "plan, then gives a final confirmation before any apply."
            ),
            "isolation": (
                "Fixes are built and tested in an isolated clone of the "
                "job, never against the production job. Production is "
                "touched only at apply, after the human's confirmation "
                "is on record."
            ),
            "learning_loop": (
                "When an unknown incident is resolved and approved, IDO "
                "proposes a library entry — the error signature and the "
                "fix — and emails it to the human approver. Only after "
                "the human approves the proposal is it promoted into the "
                "library, so the same failure is classified as known "
                "(Track A) next time."
            ),
            "site_boundary": (
                "This website is a published description of IDO, not a "
                "control surface. It cannot run IDO, approve anything, "
                "send email, or touch AWS. Approval happens only in "
                "IDO's own email flow, with a human."
            ),
        },
    }

    out = ROOT / "data" / "incidents.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
