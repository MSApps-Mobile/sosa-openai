"""
SOSA™ Audit — Compliance checker for OpenAI agents.

Audits any OpenAI Agents SDK agent or AgentKit connector
against SOSA compliance levels L1-L3.
"""

from dataclasses import dataclass, field
from typing import Any


@dataclass
class AuditResult:
    """Result of a single compliance check."""
    pillar: str
    check: str
    passed: bool
    detail: str = ""


@dataclass
class SOSAAudit:
    """Full SOSA audit report."""
    agent_name: str
    compliance_level: int
    results: list[AuditResult] = field(default_factory=list)

    @property
    def passed(self) -> bool:
        return all(r.passed for r in self.results)
    @property
    def score(self) -> str:
        passed = sum(1 for r in self.results if r.passed)
        total = len(self.results)
        return f"{passed}/{total}"

    def summary(self) -> str:
        lines = [
            f"SOSA™ Audit Report: {self.agent_name}",
            f"Target Compliance Level: L{self.compliance_level}",
            f"Score: {self.score}",
            f"Status: {'✅ PASSED' if self.passed else '❌ FAILED'}",
            "",
        ]
        for pillar in ["Supervised", "Orchestrated", "Secured", "Agents"]:
            pillar_results = [r for r in self.results if r.pillar == pillar]
            if pillar_results:
                lines.append(f"  {pillar}:")
                for r in pillar_results:
                    icon = "✅" if r.passed else "❌"
                    lines.append(f"    {icon} {r.check}: {r.detail}")
        return "\n".join(lines)


def audit_agent(agent: Any, compliance_level: int = 2) -> SOSAAudit:
    """
    Audit an OpenAI Agents SDK agent against SOSA compliance.

    Args:
        agent: An openai-agents Agent instance
        compliance_level: Target SOSA level (1, 2, or 3)
    """    name = getattr(agent, "name", "unknown")
    audit = SOSAAudit(agent_name=name, compliance_level=compliance_level)

    # L1: Basic checks
    instructions = getattr(agent, "instructions", None)
    audit.results.append(AuditResult(
        pillar="Agents", check="Role specification",
        passed=bool(instructions and len(str(instructions)) > 10),
        detail="Agent has instructions" if instructions else "No instructions set"
    ))

    tools = getattr(agent, "tools", [])
    audit.results.append(AuditResult(
        pillar="Agents", check="Tool manifest",
        passed=len(tools) > 0,
        detail=f"{len(tools)} tools declared" if tools else "No tools declared"
    ))

    # L2: Standard checks
    if compliance_level >= 2:
        guardrails = getattr(agent, "input_guardrails", [])
        audit.results.append(AuditResult(
            pillar="Secured", check="Input guardrails",
            passed=len(guardrails) > 0,
            detail=f"{len(guardrails)} guardrail(s) active" if guardrails else "No input guardrails"
        ))

        output_guardrails = getattr(agent, "output_guardrails", [])
        audit.results.append(AuditResult(
            pillar="Secured", check="Output guardrails",
            passed=len(output_guardrails) > 0,
            detail=f"{len(output_guardrails)} output guardrail(s)" if output_guardrails else "No output guardrails"
        ))
    # L3: Full checks
    if compliance_level >= 3:
        handoffs = getattr(agent, "handoffs", [])
        audit.results.append(AuditResult(
            pillar="Supervised", check="Escalation via handoffs",
            passed=len(handoffs) > 0,
            detail=f"{len(handoffs)} handoff(s) configured" if handoffs else "No handoffs — no human escalation path"
        ))

        # Check for SOSA guardrail specifically
        from .guardrail import SOSAGuardrail
        has_sosa = any(isinstance(g, SOSAGuardrail) for g in guardrails)
        audit.results.append(AuditResult(
            pillar="Supervised", check="SOSA trust gradient",
            passed=has_sosa,
            detail="SOSAGuardrail active" if has_sosa else "No SOSA trust gradient — add SOSAGuardrail"
        ))

    return audit


def audit_connector_registry(connectors: list[Any], compliance_level: int = 2) -> SOSAAudit:
    """Audit AgentKit Connector Registry entries against SOSA."""
    audit = SOSAAudit(agent_name="ConnectorRegistry", compliance_level=compliance_level)

    for conn in connectors:
        name = getattr(conn, "name", str(conn))
        has_description = bool(getattr(conn, "description", None))
        audit.results.append(AuditResult(
            pillar="Agents", check=f"Connector '{name}' role spec",
            passed=has_description,
            detail="Has description" if has_description else "Missing description/role spec"
        ))

    return audit
