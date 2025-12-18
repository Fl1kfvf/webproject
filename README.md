# Заметки ВЕБ

## 💡 Описание
Веб-приложение на Flask с REST API и веб-интерфейсом. Пользователи могут:
- Регистрироваться и входить
- Создавать, редактировать, удалять личные заметки
- Администратор может управлять всеми заметками

## 🛠 Технологии
- Flask + Blueprints
- SQLAlchemy (ORM)
- Flask-Login (аутентификация)
- Jinja2 + шаблоны (base.html)
- RESTful API
- Bootstrap 5 (через CDN)
- Тестирование через pytest

## ▶️ Запуск
1. `git clone ...`
2. `cd tasknote`
3. `python -m venv venv && source venv/bin/activate` (Linux/Mac)  
   или `venv\Scripts\activate` (Windows)
4. `pip install -r requirements.txt`
5. `python run.py`
6. Откройте http://127.0.0.1:5000

## 🧪 Тесты
```bash
pytest tests/

