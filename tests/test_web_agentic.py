"""Tests for the IDO Open Agentic Web site (MVP Profile 0.3).

These check the published artifacts the way the spec does (sections
2.1-2.2, 3.2-3.3): the manifest and the resolved network agree, every
reference resolves, the discovery files match the manifest, and the
data the site shows is the data in its committed sources — no drift,
no invented numbers, no IDO internals.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


MANIFEST = load(ROOT / "agent-manifest.json")
NETWORK = load(ROOT / "ido_ops.network.json")
DATA = load(ROOT / "data" / "incidents.json")


def test_all_site_json_parses():
    json_files = list(ROOT.rglob("*.json"))
    assert len(json_files) >= 8
    for path in json_files:
        load(path)


def test_builder_check_passes():
    result = subprocess.run(
        [sys.executable, str(ROOT / "tools" / "build_network.py"), "--check"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_manifest_network_agreement():
    entry = MANIFEST["networks"][0]
    assert entry["name"] == "ido_ops"
    assert entry["hocon"] == "./ido_ops.network.json"
    agents = {t["name"]: t for t in NETWORK["tools"]}
    assert entry["front_man"] in agents
    assert entry["description"] == NETWORK["metadata"]["description"]
    assert entry["sample_queries"] == NETWORK["metadata"]["sample_queries"]


def test_every_tool_reference_resolves():
    names = {t["name"] for t in NETWORK["tools"]}
    for agent in NETWORK["tools"]:
        for ref in agent.get("tools", []):
            assert (
                ref in names or ref.startswith("http://") or ref.startswith("https://")
            ), f"{agent['name']} -> {ref}"


def test_website_tools_match_manifest_and_actions_module():
    manifest_tools = {f"website_{a}" for a in MANIFEST["actions"]["agentTools"]}
    stubs = {t["name"] for t in NETWORK["tools"] if "toolbox" in t}
    assert stubs == manifest_tools
    used = {
        ref
        for t in NETWORK["tools"]
        for ref in t.get("tools", [])
        if ref.startswith("website_")
    }
    assert used == manifest_tools
    actions_js = (ROOT / "site-actions.js").read_text(encoding="utf-8")
    for action in MANIFEST["actions"]["agentTools"]:
        assert f'name: "{action}"' in actions_js
    # All site actions are reads: the site must offer no way to act.
    assert actions_js.count('effect: "read"') == len(MANIFEST["actions"]["agentTools"])
    assert 'effect: "write"' not in actions_js
    assert 'effect: "irreversible"' not in actions_js


def test_discovery_files_match_manifest():
    assert load(ROOT / "agent-mcp.json") == MANIFEST["agent_mcp"]
    assert load(ROOT / ".well-known" / "nsdeploy.json") == MANIFEST["linking"]
    assert load(ROOT / ".well-known" / "nsdeploy-agent.json") == MANIFEST["agent_mcp"]
    links = load(ROOT / "links.json")
    assert links == {"version": 1, "networks": {"ido_ops": {}}}


def test_network_is_expanded_and_honest():
    blob = json.dumps(NETWORK)
    assert "{grounding_rules}" not in blob
    assert "{site_name}" not in blob
    assert "TODO" not in blob
    front = next(t for t in NETWORK["tools"] if t["name"] == "ido_ops_guide")
    for specialist in (
        "incident_analyst",
        "fix_developer",
        "approval_gatekeeper",
        "system_operator",
    ):
        assert specialist in front["tools"]
    # The descriptor must keep approval human, never the agent's.
    assert "This site cannot approve or reject a fix" in blob
    assert "never applies an update by itself" in blob


def test_site_data_matches_sources():
    taxonomy_src = load(ROOT / "tools" / "taxonomy.json")
    assert DATA["taxonomy"] == taxonomy_src["types"]
    assert len(DATA["taxonomy"]) == 16
    walks_src = load(ROOT / "tools" / "walkthroughs.json")
    assert DATA["walkthroughs"] == walks_src["walkthroughs"]
    tracks = {w["track"] for w in DATA["walkthroughs"]}
    assert tracks == {"A", "B"}
    for walk in DATA["walkthroughs"]:
        assert len(walk["steps"]) == 9
        titles = " ".join(s["title"] for s in walk["steps"])
        assert "EMAIL 1" in titles  # every run starts with the failure notice


def test_system_facts_are_the_published_ones():
    system = DATA["system"]
    assert len(system["aws_services"]) == 10
    for fn in ("ido-pipeline", "ido-apply", "ido-approval-gateway"):
        assert fn in system["deployment"]
    assert "Bedrock invoked at runtime" in system["deployment"]
    assert "59/59" in system["verification"]
    assert system["devpost"] == (
        "https://devpost.com/software/intelligent-data-operations-ido"
    )


def test_no_ido_internals_anywhere():
    forbidden = [
        re.compile(r"AKIA[0-9A-Z]{16}"),          # AWS access key ids
        re.compile(r"lambda-url\."),              # function URLs
        re.compile(r"\.on\.aws/"),                # function URL hosts
        re.compile(r"-\d{12}\b"),                 # account-id-suffixed buckets
        re.compile("TEK-" + "AAIDM01"),           # AWS profile names
        re.compile("IDO-" + "IAM-Role"),          # IAM role names
        re.compile(r"karpandey" + r"@teksystems\.com"),  # approver mailbox
    ]
    for path in ROOT.rglob("*"):
        if (
            path.is_file()
            and ".git" not in path.parts
            and "__pycache__" not in path.parts
            and path.suffix != ".pyc"
        ):
            text = path.read_text(encoding="utf-8", errors="ignore")
            for pattern in forbidden:
                assert not pattern.search(text), f"{pattern.pattern} in {path}"


def test_index_links_the_descriptor():
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    assert 'rel="agent-manifest"' in html
    assert "ido_ops.network.json" in html
    assert "devpost.com/software/intelligent-data-operations-ido" in html
