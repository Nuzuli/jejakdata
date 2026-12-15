import json

from jejakdata.cli import main


def test_cli_hp(capsys):
    assert main(["hp", "081234567890"]) == 0
    out = capsys.readouterr().out
    assert "Telkomsel" in out and "345678" not in out


def test_cli_hp_json(capsys):
    assert main(["hp", "081234567890", "--json"]) == 0
    data = json.loads(capsys.readouterr().out)
    assert data["score"] == 100


def test_cli_panduan_id(capsys):
    assert main(["panduan", "--lang", "id"]) == 0
    out = capsys.readouterr().out
    assert "idebku.ojk.go.id" in out and "157" in out


def test_cli_invalid_email_exit_1(capsys):
    assert main(["email", "bukan-email"]) == 1
