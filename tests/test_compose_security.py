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


def test_wazuh_runtime_assets_and_secret_rendering_template_exist():
    implementation = ROOT / "03-implementation"
    required = [
        implementation / "generate-indexer-certs.yml",
        implementation / "config/certs.yml",
        implementation / "config/wazuh_indexer/wazuh.indexer.yml",
        implementation / "config/wazuh_indexer/internal_users.yml",
        implementation / "config/wazuh_dashboard/opensearch_dashboards.yml",
        implementation / "config/wazuh_dashboard/wazuh.yml",
        implementation / "render_dashboard_config.py",
        implementation / "DEPLOYMENT.md",
    ]
    assert all(path.is_file() for path in required)
    compose_text = (implementation / "docker-compose.yml").read_text(encoding="utf-8")
    assert "wazuh/wazuh-manager:4.7.0" in compose_text
    assert "config/generated/wazuh.yml" in compose_text
    assert "127.0.0.1:" in compose_text
