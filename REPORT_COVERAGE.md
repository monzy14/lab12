# Отчёт о покрытии (ЛР 12)

```
Name                                      Stmts   Miss  Cover
-------------------------------------------------------------
main.py                                      72      4    94%
src/recipecli/__init__.py                     4      0   100%
src/recipecli/analyzers/__init__.py           2      0   100%
src/recipecli/analyzers/analyzer.py          16      0   100%
src/recipecli/decorators/__init__.py          2      0   100%
src/recipecli/decorators/tools.py            33      0   100%
src/recipecli/factories/__init__.py           2      0   100%
src/recipecli/factories/transformers.py      23      0   100%
src/recipecli/logger.py                      18      0   100%
src/recipecli/pipeline/__init__.py            2      0   100%
src/recipecli/pipeline/processor.py          17      0   100%
-------------------------------------------------------------
TOTAL                                       191      4    98%
```

## Анализ
Общее покрытие 98% (требуется не менее 70%).
Хуже всего покрыт `main.py` (94%): тесты не вызывают обработку непредвиденной ошибки (код выхода 3) и блок `if __name__ == "__main__"`.
Остальные модули покрыты полностью.
