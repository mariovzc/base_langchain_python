from app.main import list_skills, main


def test_list_skills_mentions_resumir():
    assert "resumir" in list_skills()


def test_main_without_args_lists(capsys):
    main([])
    assert "Skills disponibles" in capsys.readouterr().out
