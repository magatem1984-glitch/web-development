# Лабораторные работы № 1–5 по Django

Темирханов Магомед Закриевич, ПИЖ-б-о-25-1. Вариант 3 для работ № 2 и № 4.

## Запуск в WSL

Распакуй архив и зайди в папку `django_labs_temirkhanov`, где лежат `manage.py` и `requirements.txt`. Нужны Python 3.10+ и модуль `venv`. Если при создании окружения Ubuntu сообщает об отсутствии `ensurepip`, установи пакет `python3-venv`.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata demo
python manage.py createsuperuser
python manage.py runserver
```

Открой `http://127.0.0.1:8000/` в браузере. Вход в админку по адресу `http://127.0.0.1:8000/admin/` с данными, которые ввёл в `createsuperuser`. Учебные данные загружаются командой `loaddata demo` один раз при первой настройке.

Для демонстрации первой работы останови сервер через **Ctrl+C** и запусти отдельный режим `python manage.py runserver --settings=config.lab1_settings`. В этом режиме `/news/` и `/news/test/` возвращают текст.

## Отчёты

1. [Виртуальное окружение и маршруты](reports/lab01/README.md)
2. [Модели и CRUD · вариант 3](reports/lab02/README.md)
3. [Шаблоны и админка](reports/lab03/README.md)
4. [Связи моделей · вариант 3](reports/lab04/README.md)
5. [Теги, фильтры и оформление](reports/lab05/README.md)

Чтобы посмотреть отчёт вместе со скриншотами в VS Code, открой нужный `README.md` и нажми **Ctrl+Shift+V**.
