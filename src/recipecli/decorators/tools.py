"""Декораторы из Задания 2 ЛР №8."""

import functools
import logging
from typing import Any, Callable

logger = logging.getLogger("recipecli")


def log_calls(func: Callable[..., Any]) -> Callable[..., Any]:
    """Логирует вызов функции, аргументы и результат."""
    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        logger.debug(f"[LOG] Вызов '{func.__name__}' с аргументами {args} {kwargs}")
        result = func(*args, **kwargs)
        logger.debug(f"[LOG] Результат: {result}")
        return result
    return wrapper


def count_calls(func: Callable[..., Any]) -> Callable[..., Any]:
    """Подсчитывает количество вызовов декорируемой функции."""
    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        wrapper.call_count += 1
        return func(*args, **kwargs)
    wrapper.call_count = 0
    return wrapper


def retry(times: int = 3) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Повторяет вызов функции при возникновении исключения."""
    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            last_exception = None
            for _ in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    logger.warning(f"[RETRY] {func.__name__}: {e}")
            raise last_exception  # type: ignore[misc]
        return wrapper
    return decorator
