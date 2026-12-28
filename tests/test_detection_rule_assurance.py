from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "03-implementation" / "detection_rule_assurance.py"
SPEC = spec_from_file_location("detection_rule_assurance", MODULE_PATH)
assert SPEC and SPEC.loader
MODULE = module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def test_existing_custom_wazuh_rules_pass_static_assurance():
    rules = MODULE.validate_detection_rules(str(ROOT / "03-implementation" / "local_rules.xml"))
    assert [rule["rule_id"] for rule in rules] == [100001, 100002, 100003]
    assert rules[0]["frequency"] == 6
    assert rules[0]["timeframe"] == 120
    assert all(rule["mitre_ids"] for rule in rules)


def test_duplicate_ids_and_invalid_mitre_references_are_rejected(tmp_path):
    duplicate = tmp_path / "duplicate.xml"
    duplicate.write_text(
        '<group name="test,">'
        '<rule id="100001" level="5"><description>Valid first rule</description><mitre><id>T1110</id></mitre><group>test,</group></rule>'
        '<rule id="100001" level="5"><description>Valid second rule</description><mitre><id>T1110</id></mitre><group>test,</group></rule>'
        '</group>',
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="duplicate rule ID"):
        MODULE.validate_detection_rules(str(duplicate))

    invalid = tmp_path / "invalid.xml"
    invalid.write_text(
        '<group name="test,"><rule id="100010" level="5">'
        '<description>Invalid technique reference</description><mitre><id>ATTACK-1110</id></mitre>'
        '<group>test,</group></rule></group>',
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="MITRE"):
        MODULE.validate_detection_rules(str(invalid))


def test_correlation_requires_both_thresholds_and_source_key(tmp_path):
    path = tmp_path / "correlation.xml"
    path.write_text(
        '<group name="test,"><rule id="100020" level="5" frequency="6">'
        '<description>Incomplete correlation declaration</description>'
        '<mitre><id>T1110</id></mitre><group>test,</group></rule></group>',
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="frequency and timeframe"):
        MODULE.validate_detection_rules(str(path))


def test_malformed_xml_and_invalid_custom_rule_range_are_rejected(tmp_path):
    malformed = tmp_path / "malformed.xml"
    malformed.write_text("<group><rule>", encoding="utf-8")
    with pytest.raises(ValueError, match="well-formed XML"):
        MODULE.validate_detection_rules(str(malformed))

    invalid_id = tmp_path / "id.xml"
    invalid_id.write_text(
        '<group name="test,"><rule id="5710" level="5">'
        '<description>Invalid custom rule range</description><mitre><id>T1110</id></mitre>'
        '<group>test,</group></rule></group>',
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="100000-199999"):
        MODULE.validate_detection_rules(str(invalid_id))


def test_brute_force_response_requires_fail_closed_validation_approval_and_rollback():
    playbook_path = ROOT / "03-implementation" / "brute-force-playbook.yaml"
    playbook = yaml.safe_load(playbook_path.read_text(encoding="utf-8"))
    actions = [step["action"] for step in playbook["steps"]]
    assert actions.index("validate_ip") < actions.index("check_network_allowlist")
    assert actions.index("check_network_allowlist") < actions.index("virustotal_lookup")
    assert actions.index("virustotal_lookup") < actions.index("require_human_approval")
    assert actions.index("require_human_approval") < actions.index("firewall_block")
    reputation = next(step for step in playbook["steps"] if step["action"] == "virustotal_lookup")
    assert reputation["continue_on_fail"] is False
    approval = next(step for step in playbook["steps"] if step["action"] == "require_human_approval")
    assert approval["approval_context"]["source_event_reference_required"] is True
    block = next(step for step in playbook["steps"] if step["action"] == "firewall_block")
    rollback = next(step for step in playbook["steps"] if step["action"] == "schedule_firewall_unblock")
    assert block["duration_seconds"] == 3600
    assert rollback["delay_seconds"] == block["duration_seconds"]
