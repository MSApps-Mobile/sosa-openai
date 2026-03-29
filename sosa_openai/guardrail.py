"""
SOSA™ Guardrail for OpenAI Agents SDK

Drop-in guardrail that enforces SOSA supervision tiers
on any OpenAI agent's tool calls.
"""

from dataclasses import dataclass, field
from typing import Any
import logging

logger = logging.getLogger("sosa")


@dataclass
class SOSAConfig:
    """Configuration for SOSA governance."""

    compliance_level: int = 2  # 1, 2, or 3
    trust_gradient: dict[str, list[str]] = field(default_factory=lambda: {
        "autonomous": [],
        "notify": [],
        "approve": [],
        "blocked": [],
    })
    audit_log: bool = True
    token_budget: int | None = None  # Max tokens per run

class SOSAGuardrail:
    """
    SOSA-compliant guardrail for OpenAI Agents SDK.

    Enforces supervision tiers on tool calls:
    - autonomous: execute without approval
    - notify: execute and log for human review
    - approve: block until human confirms
    - blocked: never execute

    Usage:
        config = SOSAConfig(trust_gradient={...})
        agent = Agent(
            name="my-agent",
            input_guardrails=[SOSAGuardrail(config)]
        )
    """

    def __init__(self, config: SOSAConfig | None = None):
        self.config = config or SOSAConfig()
        self._audit_trail: list[dict[str, Any]] = []

    def classify_action(self, tool_name: str) -> str:
        """Classify a tool call against the trust gradient."""
        for tier in ["blocked", "approve", "notify", "autonomous"]:
            if tool_name in self.config.trust_gradient.get(tier, []):
                return tier
        # Default: approve (safe fallback)
        return "approve"
    def check(self, tool_name: str, args: dict[str, Any] | None = None) -> dict[str, Any]:
        """
        Check whether a tool call is permitted under SOSA governance.

        Returns:
            dict with keys: allowed (bool), tier (str), reason (str)
        """
        tier = self.classify_action(tool_name)

        result = {
            "tool": tool_name,
            "tier": tier,
            "args": args,
            "allowed": tier in ("autonomous", "notify"),
            "reason": f"Tool '{tool_name}' classified as '{tier}' under SOSA trust gradient",
        }

        if tier == "blocked":
            result["reason"] = f"Tool '{tool_name}' is BLOCKED — never permitted under SOSA policy"

        if self.config.audit_log:
            self._audit_trail.append(result)
            logger.info(f"SOSA [{tier.upper()}] {tool_name}: {'ALLOWED' if result['allowed'] else 'DENIED'}")

        return result

    @property
    def audit_trail(self) -> list[dict[str, Any]]:
        """Return the full audit trail of checked actions."""
        return self._audit_trail.copy()
