"""
Example: SOSA-governed OpenAI agent.

Shows how to wrap an OpenAI Agents SDK agent with
SOSA supervision tiers and compliance auditing.
"""

from sosa_openai import SOSAGuardrail, SOSAConfig, audit_agent

# 1. Define your trust gradient
config = SOSAConfig(
    compliance_level=2,
    trust_gradient={
        "autonomous": ["web_search", "summarize", "read_document"],
        "notify": ["send_email", "create_draft"],
        "approve": ["delete_file", "publish_post", "send_invoice"],
        "blocked": ["transfer_funds", "modify_permissions", "delete_account"],
    },
    audit_log=True,
    token_budget=50000,
)

# 2. Create the guardrail
guardrail = SOSAGuardrail(config)

# 3. Test classification
print("Action classifications:")
for tool in ["web_search", "send_email", "delete_file", "transfer_funds"]:
    result = guardrail.check(tool)
    status = "✅ ALLOWED" if result["allowed"] else "❌ DENIED"
    print(f"  {tool}: [{result['tier'].upper()}] {status}")
