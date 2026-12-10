"""Deterministic and explainable matching engine."""
from __future__ import annotations
from dataclasses import dataclass, asdict
from datetime import date
from typing import Any

@dataclass
class MatchResult:
    opportunity_id: str
    title: str
    provider: str
    score: float
    eligible: bool
    deadline_open: bool
    matched_skills: list[str]
    missing_skills: list[str]
    flags: list[str]
    reasons: list[str]

def normalise_skills(value: Any) -> set[str]:
    raw = value if isinstance(value, list) else str(value or "").replace(";", ",").split(",")
    return {str(item).strip().casefold() for item in raw if str(item).strip()}

def evaluate(profile: dict, opportunity: dict, today: date | None = None) -> MatchResult:
    today = today or date.today()
    required = normalise_skills(opportunity.get("required_skills", ""))
    learner = normalise_skills(profile.get("skills", []))
    matched = sorted(required & learner)
    missing = sorted(required - learner)
    score = round(100 * len(matched) / len(required), 1) if required else 0.0
    flags, reasons = [], []

    if not required: flags.append("missing_required_skills")
    if not opportunity.get("official_url"): flags.append("missing_official_url")
    if not opportunity.get("provider"): flags.append("missing_provider")
    if not opportunity.get("deadline"): flags.append("missing_deadline")

    deadline_open = False
    deadline_text = str(opportunity.get("deadline", "")).strip()
    if deadline_text:
        try: deadline_open = date.fromisoformat(deadline_text) >= today
        except ValueError: flags.append("invalid_deadline")

    min_education = str(opportunity.get("minimum_education", "")).strip().casefold()
    user_education = str(profile.get("education", "")).strip().casefold()
    education_match = not min_education or min_education == user_education
    eligible = education_match and deadline_open

    reasons.append(f"{len(matched)} of {len(required)} required skills matched.")
    if missing: reasons.append("Missing skills: " + ", ".join(missing) + ".")
    if not education_match: reasons.append("Education field does not match the stated requirement.")
    if not deadline_open: reasons.append("Deadline is missing, invalid or closed.")
    if flags: reasons.append("Review data-quality flags before relying on this listing.")
    if eligible: reasons.append("Structured checks passed; verify the official listing.")

    return MatchResult(str(opportunity.get("id", "")), str(opportunity.get("title", "Untitled")),
        str(opportunity.get("provider", "")), score, eligible, deadline_open,
        matched, missing, flags, reasons)

def result_dict(result: MatchResult) -> dict:
    return asdict(result)
