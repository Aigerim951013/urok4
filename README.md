# Django DRF Products API

## Описание
Учебный проект на Django + Django REST Framework: CRUD для модели Product + кастомные действия ban/unban.

## Стек
- Django
- Django REST Framework
- python-dotenv (.env)

## Выполненные пункты
1. ✅ Новый Django-проект + новое приложение (`api`)
2. ✅ Модель `Product`
3. ✅ CRUD через DRF (ModelViewSet + router)
4. ✅ Serializer для модели
5. ✅ Интеграция `.env` (python-dotenv)
6. ✅ Корректный `.gitignore` (включая `.env`, venv, sqlite и т.д.)
7. ✅ Кастомные действия:
   - POST `/api/products/<id>/ban/`
   - POST `/api/products/<id>/unban/`
   - GET для этих endpoint возвращает 405
8. ✅ Запрещено менять `is_banned` через PUT/PATCH (read_only_fields). Меняется только через ban/unban.

## Установка и запуск
```bash
python -m venv venv
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate

pip install -r requirements.txt

# создать .env рядом с manage.py
python manage.py migrate
python manage.py runserver
