# Developer Performance Analysis

Скрипт для анализа эффективности работы разработчиков на основе CSV-данных. Генерирует отчеты с агрегированной информацией по позициям сотрудников.

## Требования

- Python 3.7+
- tabulate (для красивого вывода таблиц)
- pytest и pytest-cov (для тестирования)

## Установка зависимостей

```bash
pip install -r requirements.txt
```

## Использование

### Базовый пример

```bash
python main.py --files tests/fixtures/employees1.csv tests/fixtures/employees2.csv --report performance
```

### Параметры

- `--files` (обязательный): Пути к CSV-файлам с данными о сотрудниках. Можно передать несколько файлов.
- `--report` (обязательный): Тип отчета. Доступные варианты: `performance`

### Пример выходных данных

```
Performance Report
==================================================
+--------------------+-----------------------+
| Position           |   Average Performance |
+====================+=======================+
| DevOps Engineer    |                  4.9  |
+--------------------+-----------------------+
| Backend Developer  |                  4.82 |
+--------------------+-----------------------+
| Frontend Developer |                  4.7  |
+--------------------+-----------------------+
```

## Формат CSV-файла

Файл должен содержать следующие колонки:

```csv
name,position,completed_tasks,performance,skills,team,experience_years
Alex Ivanov,Backend Developer,45,4.8,"Python, Django, PostgreSQL, Docker",API Team,5
```

## Запуск тестов

```bash
# Запуск всех тестов
python -m pytest tests/

# Запуск с отчетом о покрытии
python -m pytest tests/ --cov=src --cov-report=term-missing
```

Текущее покрытие: **96%**

## Архитектура

### Модули

- **models.py** — Модель данных `Employee`
- **data_loader.py** — Загрузка и парсинг CSV-файлов
- **reports/base.py** — Базовый класс для отчетов (расширяемая архитектура)
- **reports/performance.py** — Реализация отчета по производительности
- **output.py** — Форматирование и вывод результатов

### Расширение функционала

Для добавления нового типа отчета:

1. Создайте новый класс, наследующий `Report` в папке `src/reports/`
2. Реализуйте методы `generate()` и `get_columns()`
3. Зарегистрируйте отчет в словаре `AVAILABLE_REPORTS` в `main.py`

Пример:

```python
# src/reports/skills.py
from src.reports.base import Report

class SkillsReport(Report):
    def generate(self):
        # Реализация генерации отчета
        pass

    def get_columns(self):
        return ['Skill', 'Employee Count']
```

```python
# main.py - добавить в AVAILABLE_REPORTS
AVAILABLE_REPORTS = {
    'performance': PerformanceReport,
    'skills': SkillsReport,
}
```

## Обработка ошибок

Скрипт корректно обрабатывает следующие ошибки:

- Отсутствующие файлы
- Некорректный формат CSV
- Отсутствующие колонки
- Невалидные значения в данных
- Некорректные аргументы командной строки
