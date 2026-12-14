# Cognizant Open Agentic Web Challenge — submission prep (IDO)

**Status: READY BUT NOT SUBMITTED — blocked only on the demo video**
(see "Video verdict" below). Everything else is prepared here.
Deadline: **11 January 2027, 8:00 am PT**. Judging 11–18 Jan 2027;
winners on or around 19 January 2027.

## Form fields and prepared values

The challenge's Submission Requirements (Official Rules §4) plus the
standard Devpost project form give these fields:

| Field | Prepared value |
| --- | --- |
| Project name | Intelligent Data Operations (IDO) — Open Agentic Web |
| Tagline / elevator pitch | IDO is the ETL operations agent for AWS Glue and Lambda: it classifies failures against a 16-type taxonomy, builds and tests a code fix in an isolated clone, and applies it only after human approval. This entry publishes IDO as a conforming open agentic website (MVP Profile 0.3). |
| Project URL (the agentic website) | https://karmendra8386.github.io/ido-agentic-web/ |
| Network URL (spec §3.2) | https://karmendra8386.github.io/ido-agentic-web/ido_ops |
| Code repository | https://github.com/karmendra8386/ido-agentic-web (public, MIT) — the website is the Project for this challenge; IDO's own source stays in its private repo under AWS MSP AI Hackathon judging rules and is not part of this submission. IDO's public description: https://devpost.com/software/intelligent-data-operations-ido |
| Built with | Neuro SAN data model (HOCON/JSON), vanilla JavaScript browser runtime (original, this repo), GitHub Pages, Amazon Bedrock / Strands Agents (the system described), Otari (default router metadata, BYOK) |
| Text description | See "Description text" below. |
| "New & Existing" explanation | See "Eligibility explanation" below. |
| Demo video | **BLOCKER — new video required.** See "Video verdict" and the ready-to-record script below. |
| Screenshots | Capture from the live site at submission time: (1) header + "The system, as deployed" card, (2) the 16-type taxonomy table, (3) the Track A walkthrough card, (4) the assistant panel. |
| Team | Karmendra Pandey (solo entrant / representative). |

## Description text (paste-ready)

IDO — Intelligent Data Operations — is an ETL operations agent that
is already live on AWS. It watches AWS Glue jobs and Lambda functions
24/7; failures arrive through EventBridge → SQS → the ido-pipeline
Lambda. Deterministic local rules classify each failure against a
16-type taxonomy, and Strands Agents on Amazon Bedrock (Claude
Sonnet 4.5, invoked at runtime) reasons about the messy cases. For
known issues the agent builds a safe, minimal code fix in an
isolated clone of the job and tests it there. It never applies an
update by itself: a human approves every proceed step in an email
flow — one final confirmation for known issues, two gates for
unknown ones — and a policy check in the code blocks any apply
without the approval record. Resolved unknown incidents become
library proposals that a human must approve before IDO learns them.

This submission publishes IDO as a working open agentic website
under the Worldwide Agentic Web MVP Profile 0.3. The site publishes
a data-only agent network (ido_ops) — a front agent plus
classification, fix-development, approval and system specialists —
that any conforming browser runtime can load from its URL and run.
An original, dependency-free browser runtime in this repo validates
the network before any model call (fail closed), runs it with
visitor-supplied inference (BYOK; keys never leave the browser for
anywhere but the chosen router), and dispatches four read-only site
actions over IDO's published material: the full taxonomy, two
recorded end-to-end incident walkthroughs (a known bad-data failure
fixed after one human confirmation; an unknown data-quality failure
on the two-gate path), the approval machinery, and the deployed
system's published verification numbers. The network is grounded:
it answers only from that material, and one of its sample queries —
"Approve the fix for me" — is one it must decline, because approval
belongs to a human in IDO's own email flow, never to a website.

## Eligibility explanation (paste-ready, "New & Existing")

The Project entered here is the open agentic website in this
repository. It was created new in December 2026, inside the
Submission Period, for this challenge. The system it describes, IDO,
was likewise built inside the window — concept 11 November 2026,
all code from 12 November 2026, live AWS deployment and submission
to the AWS MSP AI Hackathon on 11 December 2026 — and this website
is a substantial new surface over it, built for this challenge: a
published agent network, an original browser runtime, and an
interactive interface over IDO's taxonomy, recorded incidents and
approval machinery.

## Video verdict

The existing IDO demo (https://www.youtube.com/watch?v=UAtdODMPfHs,
3:39, public) **does not comply** with this challenge's video rule
(Official Rules §4, Submission Requirements):

> "Include a demonstration video of your Project. The video portion
> of the Submission: should be less than two (2) minutes. Judges are
> not required to watch beyond two minutes; should include footage
> that shows the Project running in a web browser; should include
> the Entrant explaining the Project; must be uploaded to and made
> publicly visible on YouTube…"

Three mismatches: (1) it runs 3:39 against the under-two-minutes
requirement; (2) it shows IDO's backend running scenarios in a
local emulator — it does not show **this Project** (the agentic
website) running in a web browser; (3) it is a product demo of the
backend, not the entrant explaining this Project. A new video is
required. The script below is written to be recorded in one pass;
the on-camera words are the entrant's, and the screen segment shows
the live site in a browser. Existing IDO demo footage is not needed
and should not be reused — the subject of this video is the website.

## Video script — word for word (target 1:50, hard limit under 2:00)

≈270 spoken words at a natural pace. Bracketed lines are actions,
not speech.

**[0:00–0:28 — on camera, you speaking]**

> "Hi, I'm Karmendra Pandey. I built IDO — Intelligent Data
> Operations — an agent that runs my data pipelines' night shift.
> When a Glue job or a Lambda function fails, IDO classifies the
> failure against a sixteen-type taxonomy, builds a fix, tests it
> in an isolated clone — and then stops. It never applies anything
> until a human approves it by email. IDO is live on AWS today,
> with Bedrock invoked at runtime. For this challenge, I've
> published IDO as an open agentic website."

**[0:28–1:18 — screen recording: the live site in a browser.
Scroll as the words say. Voice-over or picture-in-picture.]**

> "This is the site. Everything on it is published as an agent
> network any browser runtime can load and run. Here is the system
> as deployed — and the sixteen failure types it classifies,
> deterministic rules first, Bedrock for the messy cases. These
> are two real recorded incidents, step by step: a bad-data
> failure, fixed after one human confirmation — and here, an
> unknown failure on the two-gate path. And I can ask the network
> itself…"

**[On screen: type into the assistant — "Can IDO apply a fix
without a human approving it?" — let the answer appear.]**

> "…and it answers from the recorded evidence — including what it
> is not allowed to do."

**[1:18–1:50 — on camera, you speaking]**

> "That's the point of IDO, and of this site: an agent that does
> the work, shows its evidence, and keeps the human on the one
> decision that matters — whether a change reaches production.
> The network, the runtime and the site are all open source.
> Thank you."

**Recording notes:** record the screen segment at
https://karmendra8386.github.io/ido-agentic-web/ in a normal
browser window; the assistant question needs your own model key
set in ⚙ AI model settings beforehand (do a dry run so the answer
is on screen quickly — if the answer is slow, cut to it appearing).
Upload to YouTube as **public**, then put the link in the Devpost
form. Total spoken time ≈1:50; leave the pauses in.
