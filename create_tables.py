import psycopg2
import json

database_name =input('Введите название базы данных:')
try:
    with open('config.json', 'r', encoding='utf-8') as f:
        config = json.load(f)
        db = config['database']
        print("Конфиг загружен")
except Exception as e:
    print(f'Ошибка чтения файла {e}')
    exit(100)

try:
    conn = psycopg2.connect(
        host=db['host'],
        database='postgres',
        user=db['user'],
        password=db['password'],
        port=db['port']
    )
    print("поздравляю с подключением к БД")
except Exception as e:
    print(f'Ошибка подключения {e}')
    exit(100)

conn.autocommit = True

with conn.cursor() as cur:
    try:
        cur.execute(f"DROP TABLE {database_name}")
        print(f"База данных {database_name} создана!")
    except Exception:
        print(f"База данных {database_name} уже создана ранее! Продолжайте работу")

cur.close()
conn.close()