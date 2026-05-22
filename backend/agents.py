import anthropic
import json
import re
from datetime import datetime

DEPARTMENT_KEYWORDS = {
    "IT & Cybersecurity": [
        "cyber", "digital", "technology", "data", "system", "software", "network",
        "encryption", "api", "soc", "vapt", "patch", "application", "security",
        "infrastructure", "server", "dlp", "ids", "ips", "monitoring", "ciso",
        "information security", "artificial intelligence", "ai", "platform"
    ],
    "Risk Management": [
        "risk", "exposure", "capital", "stress", "buffer", "npa", "provision",
        "loss", "climate", "carbon", "transition", "physical", "scenario",
        "stress testing", "assessment", "resilience"
    ],
    "Compliance & Legal": [
        "compliance", "legal", "regulatory", "penalty", "reporting", "audit",
        "inspection", "violation", "insider trading", "sebi", "whistle",
        "grievance", "policy", "board", "officer", "governance", "framework"
    ],
    "Treasury": [
        "treasury", "forex", "currency", "bond", "derivative", "liquidity",
        "slr", "crr", "finance", "sustainable", "green", "esg", "net zero",
        "emission", "carbon footprint"
    ],
    "Retail Banking": [
        "customer", "account", "deposit", "loan", "retail", "branch", "kyc",
        "aml", "msme", "priority sector", "lending", "credit", "onboarding",
        "ckyc", "v-cip", "beneficiary", "small business", "restructuring"
    ],
    "HR & Training": [
        "training", "skill", "employee", "staff", "certification", "awareness",
        "financial literacy", "camp", "education", "officer", "designation"
    ],
    "Finance & Accounts": [
        "accounting", "financial", "reporting", "balance", "profit", "loss",
        "income", "disclosure", "annual report", "quarterly report", "anbc"
    ],
}


class MonitorAgent:
    """
    Agent 1 — Regulatory Monitor
    Scans regulatory sources (simulated) and surfaces unprocessed circulars.
    In production: would scrape RBI, SEBI, IRDAI, MoF websites via RSS/web scraping.
    """

    name = "MonitorAgent"

    def get_pending(self, db) -> list:
        from database import Regulation
        return db.query(Regulation).filter(Regulation.status == "pending").all()

    def log(self, message: str) -> dict:
        return {"agent": self.name, "timestamp": datetime.now().isoformat(), "message": message}


class ParserAgent:
    """
    Agent 2 — Regulatory Parser
    Uses Claude to read regulatory text and extract structured Measurable Action Points (MAPs).
    """

    name = "ParserAgent"

    def __init__(self):
        self.client = anthropic.Anthropic()

    def parse_regulation(self, title: str, content: str) -> dict:
        prompt = f"""You are a senior regulatory compliance officer at Canara Bank, India.

Analyze the following regulatory circular and extract all compliance requirements as structured Measurable Action Points (MAPs).

REGULATION TITLE: {title}

REGULATION TEXT:
{content}

Return a JSON object with this exact structure:
{{
    "summary": "Clear 2-3 sentence executive summary of the regulation and its business impact",
    "compliance_deadline_days": <integer — days from today for full compliance, use the shortest deadline mentioned>,
    "priority": "<high|medium|low>",
    "maps": [
        {{
            "title": "Short, action-oriented title (max 10 words)",
            "description": "Detailed description of exactly what must be done, by whom, and how",
            "department_hint": "Which bank department should own this (e.g., IT Security, Risk Management, Retail Banking)",
            "estimated_effort_days": <integer — realistic effort in person-days>,
            "measurable_outcome": "Specific, verifiable criterion that proves this MAP is completed"
        }}
    ]
}}

Rules:
- Extract 4-8 MAPs per regulation (each requirement = one MAP)
- Make outcomes verifiable and specific
- If multiple departments could own a MAP, pick the primary owner
- Return ONLY the JSON, no markdown, no preamble"""

        message = self.client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=3000,
            messages=[{"role": "user", "content": prompt}],
        )

        raw = message.content[0].text
        raw = re.sub(r"```json\s*", "", raw)
        raw = re.sub(r"```\s*", "", raw)
        return json.loads(raw.strip())

    def log(self, message: str) -> dict:
        return {"agent": self.name, "timestamp": datetime.now().isoformat(), "message": message}


class RouterAgent:
    """
    Agent 3 — Department Router
    Assigns each MAP to the most appropriate bank department using keyword scoring
    and department context matching.
    """

    name = "RouterAgent"

    def route(self, title: str, description: str, hint: str) -> str:
        text = f"{title} {description} {hint}".lower()

        scores: dict[str, int] = {}
        for dept, keywords in DEPARTMENT_KEYWORDS.items():
            scores[dept] = sum(1 for kw in keywords if kw in text)

        best = max(scores, key=scores.get)

        if scores[best] == 0:
            for dept in DEPARTMENT_KEYWORDS:
                if any(word in dept.lower() for word in hint.lower().split()):
                    return dept
            return "Compliance & Legal"

        return best

    def log(self, message: str) -> dict:
        return {"agent": self.name, "timestamp": datetime.now().isoformat(), "message": message}


class ValidatorAgent:
    """
    Agent 4 — Completion Validator
    Uses Claude to assess whether submitted evidence genuinely proves a MAP is complete.
    Provides confidence score and identifies gaps.
    """

    name = "ValidatorAgent"

    def __init__(self):
        self.client = anthropic.Anthropic()

    def validate(self, map_title: str, measurable_outcome: str, evidence: str) -> dict:
        prompt = f"""You are a regulatory audit specialist validating compliance completion for Canara Bank.

MAP TITLE: {map_title}
REQUIRED MEASURABLE OUTCOME: {measurable_outcome}
SUBMITTED EVIDENCE: {evidence}

Assess whether the submitted evidence adequately proves the required outcome has been achieved.

Return JSON:
{{
    "is_valid": <true|false>,
    "confidence": <0.0 to 1.0>,
    "reason": "Brief explanation of your assessment",
    "gaps": ["specific item missing or unclear", "..."]
}}

Be rigorous — partial evidence is not valid. Return ONLY the JSON."""

        message = self.client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=600,
            messages=[{"role": "user", "content": prompt}],
        )

        raw = message.content[0].text
        raw = re.sub(r"```json\s*", "", raw)
        raw = re.sub(r"```\s*", "", raw)
        return json.loads(raw.strip())

    def log(self, message: str) -> dict:
        return {"agent": self.name, "timestamp": datetime.now().isoformat(), "message": message}
