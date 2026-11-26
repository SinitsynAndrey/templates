from pathlib import Path

import pytest

from infrastructure.config import Settings


def test_environment_overrides_dotenv(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("APP_NAME", "from-environment")
    monkeypatch.delenv("LOG_FORMAT", raising=False)
    (tmp_path / ".env").write_text("APP_NAME=from-file\nLOG_FORMAT=text\nOTHER_SETTING=ignored\n", encoding="utf-8")

    settings = Settings()

    assert settings.app_name == "from-environment"
    assert settings.log_format == "text"
