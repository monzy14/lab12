"""Тесты фабрик операций."""

import pytest

from recipecli.factories import create_heater, create_marinator, create_pipeline, create_slicer


@pytest.fixture
def ingredients():
    return ["мясо", "лук"]


@pytest.mark.parametrize("thickness", [1.0, 2.0, 5.5])
def test_slicer_adds_thickness(thickness, ingredients):
    result = create_slicer(thickness)(ingredients)
    assert result[0] == f"мясо_sliced_{thickness}mm"


def test_marinator_processes_all_ingredients(ingredients):
    result = create_marinator("соус")(ingredients)
    assert result == ["мясо_in_соус", "лук_in_соус"]


def test_heater_adds_temperature():
    assert create_heater(80)(["лук"]) == ["лук_heated_80°C"]


def test_slicer_returns_empty_list_for_empty_input():
    assert create_slicer(2.0)([]) == []


def test_heater_accepts_zero_temperature():
    assert create_heater(0)(["лук"]) == ["лук_heated_0°C"]


def test_factories_are_independent():
    first, second = create_heater(100), create_heater(200)
    assert first(["лук"]) != second(["лук"])


def test_create_pipeline_keeps_order():
    pipe = create_pipeline([create_slicer(2.0), create_heater(80)])
    assert pipe(["лук"]) == ["лук_sliced_2.0mm_heated_80°C"]
