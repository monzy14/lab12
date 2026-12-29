"""Тесты декораторов."""

import logging

import pytest

from recipecli.decorators import count_calls, log_calls, retry


def test_log_calls_logs_and_returns_result(caplog):
    @log_calls
    def add(a, b):
        return a + b

    with caplog.at_level(logging.DEBUG, logger="recipecli"):
        assert add(1, 2) == 3
    assert "add" in caplog.text


def test_count_calls_increments_counter():
    @count_calls
    def func():
        pass

    func()
    func()
    assert func.call_count == 2


def test_count_calls_counters_are_independent():
    @count_calls
    def first():
        pass

    @count_calls
    def second():
        pass

    first()
    assert second.call_count == 0


def test_retry_succeeds_after_failures():
    attempts = []

    @retry(times=3)
    def flaky():
        attempts.append(1)
        if len(attempts) < 3:
            raise ValueError("fail")
        return "ok"

    assert flaky() == "ok"


def test_retry_raises_after_all_attempts_fail():
    @retry(times=2)
    def broken():
        raise ValueError("fail")

    with pytest.raises(ValueError):
        broken()


@pytest.mark.parametrize("decorator", [log_calls, count_calls, retry()])
def test_decorator_keeps_metadata(decorator):
    def cook():
        """Готовит."""

    wrapped = decorator(cook)
    assert (wrapped.__name__, wrapped.__doc__) == ("cook", "Готовит.")
