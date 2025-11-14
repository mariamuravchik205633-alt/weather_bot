#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
SQLAlchemy 2.0 + raw SQL (text):
- Создаёт SQLite-базу с таблицами movies/actors/roles
- Заполняет данными (bulk)
- Делает выборки и печатает результаты
- Все DDL/DML пишем вручную, без ORM
"""

from pathlib import Path
from typing import Any, Dict, List

from sqlalchemy import create_engine, event, text


# ------------------------------------------------------------
# Настройки
# ------------------------------------------------------------

# Абсолютный путь к БД. Укажи путь DBeaver, если хочешь работать с тем же файлом.
# Пример для macOS: DB_PATH = Path("/Users/you/Databases/movies.db")
DB_PATH = Path("movies.db")

# Строка подключения к SQLite
DATABASE_URL = f"sqlite:///{DB_PATH.as_posix()}"

# ------------------------------------------------------------
# Инициализация Engine и PRAGMA
# ------------------------------------------------------------

engine = create_engine(
    DATABASE_URL,
    future=True,  # SQLAlchemy 2.0 style
    echo=False,   # поставь True для подробного лога SQL
    pool_pre_ping=True,
)

@event.listens_for(engine, "connect")
def set_sqlite_pragma(dbapi_connection, connection_record):
    # Включаем внешние ключи при каждом подключении
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON;")
    cursor.close()

# ------------------------------------------------------------
# SQL-блоки (DDL/DML)
# ------------------------------------------------------------

DDL = """
DROP TABLE IF EXISTS roles;
DROP TABLE IF EXISTS actors;
DROP TABLE IF EXISTS movies;

CREATE TABLE movies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    year INTEGER NOT NULL
);

CREATE TABLE actors (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    birth_year INTEGER
);

CREATE TABLE roles (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    movie_id INTEGER NOT NULL,
    actor_id INTEGER NOT NULL,
    role_name TEXT,
    FOREIGN KEY (movie_id) REFERENCES movies(id),
    FOREIGN KEY (actor_id) REFERENCES actors(id)
);
"""

# Вставка фильмов одной пачкой
INSERT_MOVIES = """
INSERT INTO movies (title, year) VALUES
('Матрица', 1999),
('Джонни Мнемоник', 1995),
('Титаник', 1997),
('Назад в будущее', 1985);
"""

# Вставка актёров одной пачкой (без комментариев внутри VALUES)
INSERT_ACTORS = """
INSERT INTO actors (name, birth_year) VALUES
('Киану Ривз', 1964),
('Кэрри-Энн Мосс', 1967),
('Лоуренс Фишбёрн', 1961),
('Хьюго Уивинг', 1960),
('Глория Фостер', 1933),
('Дина Мейер', 1968),
('Такеши Китано', 1947),
('Айс-Ти', 1958),
('Хенри Роллинз', 1961),
('Барбара Сукова', 1950),
('Леонардо Ди Каприо', 1974),
('Кейт Уинслет', 1975),
('Билли Зейн', 1966),
('Кэти Бэйтс', 1948),
('Билл Пэкстон', 1955),
('Майкл Дж. Фокс', 1961),
('Кристофер Ллойд', 1938),
('Лиа Томпсон', 1961),
('Том Уилсон', 1959),
('Криспин Гловер', 1964);
"""

# Роли — тут покажу параметризованную вставку через executemany
ROLES_ROWS: List[Dict[str, Any]] = [
    # Матрица: movie_id=1, actors 1..5
    {"movie_id": 1, "actor_id": 1, "role_name": "Нео"},
    {"movie_id": 1, "actor_id": 2, "role_name": "Тринити"},
    {"movie_id": 1, "actor_id": 3, "role_name": "Морфеус"},
    {"movie_id": 1, "actor_id": 4, "role_name": "Агент Смит"},
    {"movie_id": 1, "actor_id": 5, "role_name": "Оракул"},
    # Джонни Мнемоник: movie_id=2
    {"movie_id": 2, "actor_id": 1, "role_name": "Джонни Мнемоник"},
    {"movie_id": 2, "actor_id": 6, "role_name": "Джейн"},
    {"movie_id": 2, "actor_id": 7, "role_name": "Такаши"},
    {"movie_id": 2, "actor_id": 8, "role_name": "Дж-Боун"},
    {"movie_id": 2, "actor_id": 9, "role_name": "Спайдер"},
    # Титаник: movie_id=3
    {"movie_id": 3, "actor_id": 11, "role_name": "Джек Доусон"},
    {"movie_id": 3, "actor_id": 12, "role_name": "Роуз Дьюитт Бьюкейтер"},
    {"movie_id": 3, "actor_id": 13, "role_name": "Кэл Хокли"},
    {"movie_id": 3, "actor_id": 14, "role_name": "Молли Браун"},
    {"movie_id": 3, "actor_id": 15, "role_name": "Брок Ловетт"},
    # Назад в будущее: movie_id=4
    {"movie_id": 4, "actor_id": 16, "role_name": "Марти Макфлай"},
    {"movie_id": 4, "actor_id": 17, "role_name": "Док Браун"},
    {"movie_id": 4, "actor_id": 18, "role_name": "Лоррейн Бэйнс"},
    {"movie_id": 4, "actor_id": 19, "role_name": "Биф Таннен"},
    {"movie_id": 4, "actor_id": 20, "role_name": "Джордж Макфлай"},
]

INSERT_ROLE_PARAM = text("""
INSERT INTO roles (movie_id, actor_id, role_name)
VALUES (:movie_id, :actor_id, :role_name);
""")

# Полезные выборки
Q_LIST_TABLES = "SELECT name FROM sqlite_master WHERE type='table' ORDER BY 1;"
Q_ACTORS = "SELECT id, name, birth_year FROM actors ORDER BY id;"
Q_JOIN = """
SELECT m.title AS movie, a.name AS actor, r.role_name AS role
FROM roles r
JOIN movies m ON r.movie_id = m.id
JOIN actors a ON r.actor_id = a.id
ORDER BY m.id, r.id;
"""

# Пример параметризованного запроса
Q_ACTORS_BORN_AFTER = text("""
SELECT id, name, birth_year
FROM actors
WHERE birth_year > :year_min
ORDER BY birth_year, id;
""")

# ------------------------------------------------------------
# Функции
# ------------------------------------------------------------

def init_schema() -> None:
    with engine.begin() as conn:
        for stmt in DDL.strip().split(";"):
            stmt = stmt.strip()
            if stmt:
                conn.exec_driver_sql(stmt)

def load_reference_data() -> None:
    with engine.begin() as conn:
        conn.exec_driver_sql(INSERT_MOVIES)
        conn.exec_driver_sql(INSERT_ACTORS)
        conn.execute(INSERT_ROLE_PARAM, ROLES_ROWS)  # executemany

def print_tables() -> None:
    with engine.connect() as conn:
        rows = conn.execute(text(Q_LIST_TABLES)).fetchall()
        print("Tables:", [r[0] for r in rows])

def print_all_actors(limit: int = 10) -> None:
    with engine.connect() as conn:
        rows = conn.execute(text(Q_ACTORS)).fetchmany(limit)
        print("Actors (sample):")
        for r in rows:
            print(dict(r._mapping))

def print_joined() -> None:
    with engine.connect() as conn:
        rows = conn.execute(text(Q_JOIN)).fetchall()
        print("Movies × Actors × Roles:")
        for r in rows[:12]:
            print(dict(r._mapping))

def print_actors_born_after(year_min: int) -> None:
    with engine.connect() as conn:
        rows = conn.execute(Q_ACTORS_BORN_AFTER, {"year_min": year_min}).fetchall()
        print(f"Actors born after {year_min}:")
        for r in rows:
            print(dict(r._mapping))

# ------------------------------------------------------------
# Main
# ------------------------------------------------------------

def main():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    print(f"Using database: {DB_PATH.resolve()}")

    init_schema()
    load_reference_data()

    print_tables()
    print_all_actors(limit=8)
    print_joined()
    print_actors_born_after(1970)

if __name__ == "__main__":
    main()