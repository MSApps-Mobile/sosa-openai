# SOSA™ for OpenAI Agents SDK

**Governance layer for OpenAI's Agents SDK, AgentKit, and Codex plugins.**

Built on the [SOSA open spec](https://github.com/MSApps-Mobile/sosa-spec) — Supervised Orchestrated Secured Agents.

---

## Why This Exists

OpenAI's Agents SDK gives you Guardrails. AgentKit gives you a Connector Registry.
Neither gives you a governance framework.

SOSA-OpenAI bridges that gap — adding supervision tiers, compliance auditing, and structured execution to any OpenAI agent workflow.

## What's Included

| Component | Description |
|-----------|-------------|
| `sosa_guardrail.py` | Drop-in SOSA guardrail for the Agents SDK |
| `sosa_audit.py` | Audit any OpenAI agent against SOSA compliance levels |
| `examples/` | Reference implementations with the Agents SDK |

## Quick Start

```bash
pip install openai-agents sosa-openai

# or from source
git clone https://github.com/MSApps-Mobile/sosa-openai.git
cd sosa-openai
pip install -e .
```
## Usage with Agents SDK

```python
from agents import Agent, Runner
from sosa_openai import SOSAGuardrail, SOSAConfig

# Define SOSA config
config = SOSAConfig(
    compliance_level=2,  # L1, L2, or L3
    trust_gradient={
        "autonomous": ["search", "summarize", "read_file"],
        "notify": ["send_email", "create_document"],
        "approve": ["delete", "purchase", "publish"],
        "blocked": ["transfer_funds", "modify_permissions"]
    }
)

# Wrap your agent with SOSA governance
agent = Agent(
    name="sales-assistant",
    instructions="You help with sales outreach.",
    tools=[search_tool, email_tool],
    input_guardrails=[SOSAGuardrail(config)]
)

result = await Runner.run(agent, "Draft outreach to Acme Corp")
```

## Usage with AgentKit Connector Registry

```python
from sosa_openai import audit_connector_registry

# Audit all registered connectors against SOSA
report = audit_connector_registry(
    connectors=my_registry.list(),
    compliance_level=2
)
print(report.summary())
```
## SOSA Compliance Levels for OpenAI

| Level | What It Means for Your Agent |
|-------|------------------------------|
| L1 | Agent has instructions (role spec), pinned SDK version, no hardcoded keys |
| L2 | L1 + input guardrails active, tool calls logged, token usage tracked |
| L3 | L2 + trust gradient enforced, human approval gates, full audit trail |

## Mapping SOSA → OpenAI Primitives

| SOSA Concept | OpenAI Equivalent |
|-------------|-------------------|
| Role Spec | Agent `instructions` |
| Tool Manifest | `tools` array |
| Trust Gradient | Custom `InputGuardrail` |
| Escalation | `Handoff` to human agent |
| Audit Trail | Custom `RunHooks` |
| Token Efficiency | `Runner` usage tracking |

## Related

- [SOSA Spec](https://github.com/MSApps-Mobile/sosa-spec) — Platform-agnostic open standard
- [OpsAgent](https://github.com/MSApps-Mobile/claude-plugins) — Reference implementation (Claude)

## License

MIT

## Author

[Michal Shatz](https://linkedin.com/in/michalshatz) / [MSApps](https://msapps.mobi) / [OpsAgent](https://www.linkedin.com/company/opsagent)
