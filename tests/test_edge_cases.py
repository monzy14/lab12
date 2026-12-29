"""Граничные случаи и обработка исключений."""

import sys

import pytest

import main
from recipecli.factories import create_heater
from recipecli.pipeline import CookingPipeline


@pytest.fixture
def run_cli(tmp_path, monkeypatch):
    """Запускает CLI во временной папке и возвращает код выхода."""
    monkeypatch.chdir(tmp_path)

    def run(*args):
        monkeypatch.setattr(sys, "argv", ["main.py", *args])
        return main.main()

    return run


def test_empty_pipeline_returns_same_data():
    assert CookingPipeline([]).process(["лук"]) == ["лук"]


def test_none_input_raises_type_error():
    with pytest.raises(TypeError):
        create_heater(180)(None)


def test_missing_file_returns_code_2(run_cli):
    assert run_cli("-i", "нет_такого.txt") == 2


def test_empty_file_returns_code_1(run_cli, tmp_path):
    (tmp_path / "empty.txt").write_text("", encoding="utf-8")
    assert run_cli("-i", "empty.txt") == 1


@pytest.mark.parametrize("mode", ["process", "analyze", "stats"])
def test_each_mode_returns_code_0(run_cli, tmp_path, mode):
    (tmp_path / "in.txt").write_text("лук\n", encoding="utf-8")
    assert run_cli("-i", "in.txt", "-m", mode) == 0
