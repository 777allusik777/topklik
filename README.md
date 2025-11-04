# TopKlik Autotests

Автотесты для сервиса TopKlik на Playwright + Python

## Запуск тестов

```bash
# Установка зависимостей
pip install -r requirements.txt
playwright install

# Запуск всех тестов
pytest

# Запуск с Allure отчетом
pytest --alluredir=allure-results
allure serve allure-results