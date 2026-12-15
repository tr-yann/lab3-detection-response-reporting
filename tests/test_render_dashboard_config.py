from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "03-implementation"))
from render_dashboard_config import render


def test_render_replaces_exactly_one_placeholder_and_restricts_permissions(tmp_path):
    env_file = tmp_path / ".env"
    template = tmp_path / "wazuh.yml.template"
    output = tmp_path / "generated" / "wazuh.yml"
    env_file.write_text("WAZUH_API_PASSWORD=StrongApiPass1?\n", encoding="utf-8")
    template.write_text('password: "__WAZUH_API_PASSWORD__"\n', encoding="utf-8")

    result = render(env_file, template, output)

    assert result == output
    assert output.read_text(encoding="utf-8") == 'password: "StrongApiPass1?"\n'
    assert output.stat().st_mode & 0o777 == 0o600


@pytest.mark.parametrize("password", ["short1?", "NoDigitsHere?", "NoSymbol123", "Contains$Dollar1"])
def test_render_rejects_weak_or_unsupported_passwords(tmp_path, password):
    env_file = tmp_path / ".env"
    template = tmp_path / "wazuh.yml.template"
    output = tmp_path / "generated" / "wazuh.yml"
    env_file.write_text(f"WAZUH_API_PASSWORD={password}\n", encoding="utf-8")
    template.write_text('password: "__WAZUH_API_PASSWORD__"\n', encoding="utf-8")

    with pytest.raises(ValueError):
        render(env_file, template, output)

    assert not output.exists()


def test_render_rejects_missing_or_duplicate_template_placeholder(tmp_path):
    env_file = tmp_path / ".env"
    template = tmp_path / "wazuh.yml.template"
    output = tmp_path / "generated" / "wazuh.yml"
    env_file.write_text("WAZUH_API_PASSWORD=StrongApiPass1?\n", encoding="utf-8")
    template.write_text('password: "no-placeholder"\n', encoding="utf-8")

    with pytest.raises(ValueError, match="exactly one"):
        render(env_file, template, output)
