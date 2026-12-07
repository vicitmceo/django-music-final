# Music Final Project

Фінальний проєкт курсу Django: музичний сервіс. Поки що — лише моделі та міграція, таблиці порожні.

## Моделі (`catalog/models.py`)
| Модель | Поля |
|--------|------|
| Genre | name, slug, description, is_active, created_at |
| Artist | name, country, formed_year, bio, website, genres (M2M) |
| Album | title, artist (FK), genre (FK), release_date, label, cover |
| Track | title, album (FK), number, duration_seconds, is_explicit, plays_count |
| Playlist | name, description, owner (FK User), tracks (M2M), is_public, created_at |

Міграція: `catalog/migrations/0001_initial.py`.

## Запуск
```
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
