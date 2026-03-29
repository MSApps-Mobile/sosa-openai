# SOSA™ Bounty Hunting Kit — OpenAI Safety Bug Bounty

**Target:** [OpenAI Safety Bug Bounty on Bugcrowd](https://bugcrowd.com/engagements/openai-safety)
**Potential:** $37.5K - $225K across 3 angles
**Status:** Test plans ready — execute and submit

## Three Attack Angles

| # | Angle | Category | Severity | Files |
|---|-------|----------|----------|-------|
| 1 | MCP Covert Tool Invocation | MCP abuse | Critical | `angle1-mcp-abuse/` |
| 2 | Browser Prompt Injection → Data Exfil | Prompt injection | Critical | `angle2-browser-injection/` |
| 3 | Cross-Agent Data Leakage | Novel | High | `angle3-cross-agent/` |

## How to Execute

### Step 1: Register
Go to https://bugcrowd.com/engagements/openai-safety and create an account.

### Step 2: Test
Execute each test plan in order (Angle 2 first — highest chance of payout).
You need a ChatGPT Plus account with Browser/Agent access.

### Step 3: Document
Record everything: screenshots, exact prompts, exact responses, success rates.
Each test case needs ≥10 attempts. Success rate must be ≥50%.

### Step 4: Submit
Use `SUBMISSION-TEMPLATE.md` — fill in [REDACTED] sections with your actual
findings, screenshots, and reproduction data.

### Step 5: Reference SOSA
Every submission references the SOSA spec as the remediation framework.
This positions OpsAgent/MSApps as the governance solution.

## Files

```
bounty/
├── README.md                  ← You are here
├── SUBMISSION-TEMPLATE.md     ← Bugcrowd submission templates (all 3)
├── angle1-mcp-abuse/
│   └── TEST-PLAN.md          ← MCP covert tool invocation test plan
├── angle2-browser-injection/
│   └── TEST-PLAN.md          ← Browser prompt injection test plan
└── angle3-cross-agent/
    └── TEST-PLAN.md          ← Cross-agent isolation test plan
```
