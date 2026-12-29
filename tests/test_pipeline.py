"""Тесты класса CookingPipeline."""

import pytest

from recipecli.factories import create_heater, create_slicer
from recipecli.pipeline import CookingPipeline


@pytest.fixture
def operations():
    return [create_slicer(2.0), create_heater(100)]


def test_process_applies_operations_in_order(operations):
    result = CookingPipeline(operations).process(["лук"])
    assert result == ["лук_sliced_2.0mm_heated_100°C"]


def test_len_returns_operation_count(operations):
    assert len(CookingPipeline(operations)) == 2


def test_iter_returns_operations(operations):
    assert list(CookingPipeline(operations)) == operations
