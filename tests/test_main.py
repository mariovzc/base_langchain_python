from app.main import list_skills, main


def test_list_skills_mentions_resumir():
    assert "resumir" in list_skills()


def test_main_without_args_lists(capsys, monkeypatch):
    monkeypatch.setenv("CHECK_UPDATES", "0")
    main([])
    assert "Skills disponibles" in capsys.readouterr().out


def test_main_check_flag(capsys, monkeypatch):
    monkeypatch.setattr("app.main.run_checks", lambda: ["algo viejo"])
    main(["--check"])
    assert "[aviso] algo viejo" in capsys.readouterr().out
