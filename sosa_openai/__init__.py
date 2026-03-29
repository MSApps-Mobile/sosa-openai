"""SOSA™ for OpenAI Agents SDK — Governance layer for production-grade AI agents."""

from .guardrail import SOSAGuardrail, SOSAConfig
from .audit import SOSAAudit, audit_agent, audit_connector_registry

__version__ = "0.1.0"
__all__ = [
    "SOSAGuardrail",
    "SOSAConfig",
    "SOSAAudit",
    "audit_agent",
    "audit_connector_registry",
]
