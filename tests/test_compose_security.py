from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]


def test_wazuh_compose_requires_external_secrets_and_binds_locally():
    compose = yaml.safe_load(
        (ROOT / "03-implementation/docker-compose.yml").read_text(encoding="utf-8")
    )
    text = (ROOT / "03-implementation/docker-compose.yml").read_text(encoding="utf-8")
    assert "${WAZUH_INDEXER_PASSWORD:?" in text
    assert "${WAZUH_API_PASSWORD:?" in text
    assert "SecretPassword" not in text
    assert "MyS3cr37P450r" not in text
    for service in compose["services"].values():
        for port in service.get("ports", []):
            assert str(port).startswith("127.0.0.1:")


def test_environment_template_is_present_and_contains_placeholders_only():
    env_example = ROOT / "03-implementation/.env.example"
    content = env_example.read_text(encoding="utf-8")
    assert "replace-with-a-unique-secret" in content
    assert "replace-with-a-different-unique-secret" in content
