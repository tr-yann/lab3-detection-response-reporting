from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
IMPLEMENTATION = ROOT / "03-implementation"


def test_wazuh_500_compose_uses_pinned_images_and_loopback_ports():
    compose_text = (IMPLEMENTATION / "docker-compose.yml").read_text(encoding="utf-8")
    compose = yaml.safe_load(compose_text)
    assert compose["services"]["wazuh.manager"]["image"] == "wazuh/wazuh-manager:5.0.0"
    assert compose["services"]["wazuh.indexer"]["image"] == "wazuh/wazuh-indexer:5.0.0"
    assert compose["services"]["wazuh.dashboard"]["image"] == "wazuh/wazuh-dashboard:5.0.0"

    for service in compose["services"].values():
        for port in service.get("ports", []):
            assert str(port).startswith("127.0.0.1:")

    assert "config/credentials/indexer.env" in compose_text
    assert "config/credentials/manager.env" in compose_text
    assert "config/credentials/dashboard.env" in compose_text
    assert "local_rules.xml:/etc/wazuh-manager/rules/local_rules.xml:ro" in compose_text


def test_wazuh_environment_template_contains_only_version_configuration():
    content = (IMPLEMENTATION / ".env.example").read_text(encoding="utf-8")
    assert "WAZUH_VERSION=5.0.0" in content
    assert "WAZUH_IMAGE_VERSION=5.0.0" in content
    assert "INDEXER_HEAP_SIZE=2g" in content
    assert "PASSWORD=" not in content


def test_wazuh_setup_assets_and_generated_secret_controls_exist():
    required = [
        IMPLEMENTATION / "config.yml.example",
        IMPLEMENTATION / "setup_wazuh.sh",
        IMPLEMENTATION / "tools/utils/deployment/certificates-conf.sh",
        IMPLEMENTATION / "tools/utils/deployment/credentials-conf.sh",
        IMPLEMENTATION / "build-docker-images/shared/password-policy.sh",
        IMPLEMENTATION / "DEPLOYMENT.en.md",
    ]
    assert all(path.is_file() for path in required)

    setup = (IMPLEMENTATION / "setup_wazuh.sh").read_text(encoding="utf-8")
    credentials = (IMPLEMENTATION / "tools/utils/deployment/credentials-conf.sh").read_text(encoding="utf-8")
    assert "wazuh-certs-tool-5.0.0.sh" in setup
    assert "credentials-conf.sh" in setup
    assert "common_passwordGenerate" in credentials
    assert "umask 077" in credentials


def test_wazuh_password_policy_generates_a_valid_random_secret():
    import re
    import subprocess

    policy = IMPLEMENTATION / "build-docker-images/shared/password-policy.sh"
    script = f'source "{policy}"; password=$(common_passwordGenerate); common_passwordValidate "$password"; printf "%s" "$password"'
    result = subprocess.run(["bash", "-c", script], capture_output=True, text=True, check=True)
    password = result.stdout
    assert 12 <= len(password) <= 64
    assert re.search(r"[A-Z]", password)
    assert re.search(r"[a-z]", password)
    assert re.search(r"[0-9]", password)
    assert re.search(r"[.,_+:@%^=~-]", password)


def test_wazuh_password_policy_rejects_weak_secret():
    import subprocess

    policy = IMPLEMENTATION / "build-docker-images/shared/password-policy.sh"
    script = f'source "{policy}"; common_passwordValidate "weak-password"'
    result = subprocess.run(["bash", "-c", script], capture_output=True, text=True)
    assert result.returncode != 0
    assert "at least one uppercase letter" in result.stderr


def test_local_certificate_configuration_uses_loopback_and_compose_dns():
    config = yaml.safe_load((IMPLEMENTATION / "config.yml.example").read_text(encoding="utf-8"))
    manager = config["nodes"]["manager"][0]
    assert manager["ip"] == "127.0.0.1"
    assert "wazuh.manager" in manager["dns"]
