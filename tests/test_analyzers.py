"""Тесты класса Recipe."""

import pytest

from recipecli.analyzers import Recipe
from recipecli.factories import create_slicer


@pytest.fixture
def recipe():
    return Recipe(["мясо", "лук", "морковь", "соль"])


def test_len_returns_ingredient_count(recipe):
    assert len(recipe) == 4


def test_call_applies_operation(recipe):
    recipe(create_slicer(3.0))
    assert "мясо_sliced_3.0mm" in str(recipe)


def test_history_stores_operation_names(recipe):
    recipe(create_slicer(3.0))
    assert recipe.history() == ["Резка 3.0мм"]


def test_str_shows_only_three_ingredients(recipe):
    assert str(recipe) == "Recipe: мясо, лук, морковь"
