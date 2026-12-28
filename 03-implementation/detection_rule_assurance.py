"""Static assurance checks for Wazuh custom detection rules."""
from __future__ import annotations

import re
import xml.etree.ElementTree as ET
from pathlib import Path


MITRE_PATTERN = re.compile(r"T\d{4}(?:\.\d{3})?$")


def validate_detection_rules(filepath: str) -> list[dict[str, object]]:
    """Parse and validate custom rule metadata and correlation declarations.

    This checks XML structure and declared metadata only. It does not execute
    rules, replay events, validate decoder behaviour or measure detection quality.
    """
    path = Path(filepath)
    if not path.is_file():
        raise FileNotFoundError(f"Detection rules file not found: {path}")
    try:
        root = ET.parse(path).getroot()
    except ET.ParseError as exc:
        raise ValueError("Detection rules must be well-formed XML") from exc
    if root.tag != "group":
        raise ValueError("Detection rules root element must be group")

    results: list[dict[str, object]] = []
    seen: set[int] = set()
    for rule in root.findall("rule"):
        raw_id = rule.get("id")
        raw_level = rule.get("level")
        try:
            rule_id = int(raw_id) if raw_id is not None else -1
            level = int(raw_level) if raw_level is not None else -1
        except ValueError as exc:
            raise ValueError("rule id and level must be integers") from exc
        if not 100000 <= rule_id <= 199999:
            raise ValueError(f"rule {rule_id}: custom rule ID must be in the 100000-199999 range")
        if rule_id in seen:
            raise ValueError(f"duplicate rule ID: {rule_id}")
        seen.add(rule_id)
        if not 0 <= level <= 15:
            raise ValueError(f"rule {rule_id}: level must be between 0 and 15")

        description = rule.findtext("description", "").strip()
        if len(description) < 12:
            raise ValueError(f"rule {rule_id}: description is missing or too short")
        groups = [value.strip() for value in (rule.findtext("group", "")).split(",") if value.strip()]
        if not groups:
            raise ValueError(f"rule {rule_id}: at least one classification group is required")

        mitre_ids = [element.text.strip() for element in rule.findall("./mitre/id") if element.text and element.text.strip()]
        if not mitre_ids or any(not MITRE_PATTERN.fullmatch(value) for value in mitre_ids):
            raise ValueError(f"rule {rule_id}: valid MITRE ATT&CK technique references are required")

        frequency = rule.get("frequency")
        timeframe = rule.get("timeframe")
        if (frequency is None) != (timeframe is None):
            raise ValueError(f"rule {rule_id}: frequency and timeframe must be declared together")
        if frequency is not None:
            try:
                frequency_value, timeframe_value = int(frequency), int(timeframe or "")
            except ValueError as exc:
                raise ValueError(f"rule {rule_id}: frequency and timeframe must be integers") from exc
            if frequency_value < 2 or timeframe_value < 1:
                raise ValueError(f"rule {rule_id}: correlation threshold and timeframe must be positive")
            if rule.find("same_source_ip") is None:
                raise ValueError(f"rule {rule_id}: source-IP correlation requires same_source_ip")

        parent_sid = rule.findtext("if_matched_sid")
        if parent_sid is not None and not parent_sid.strip().isdigit():
            raise ValueError(f"rule {rule_id}: if_matched_sid must be numeric")

        fields = rule.findall("field")
        for field in fields:
            if not field.get("name") or not (field.text or "").strip():
                raise ValueError(f"rule {rule_id}: field match requires a name and value")

        results.append({
            "rule_id": rule_id,
            "level": level,
            "description": description,
            "groups": groups,
            "mitre_ids": mitre_ids,
            "frequency": int(frequency) if frequency is not None else None,
            "timeframe": int(timeframe) if timeframe is not None else None,
            "field_count": len(fields),
        })
    if not results:
        raise ValueError("at least one custom detection rule is required")
    return results
