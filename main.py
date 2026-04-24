import sqlalchemy
from sqlalchemy.orm import sessionmaker
import json

from models import create_tables, Publisher, Book, Shop, Stock, Sale

try:
    with open('config.json', 'r', encoding='utf-8') as config_file:
        config = json.load(config_file)
        db_config = config['database']

    DSN = f"postgresql://{db_config['user']}:{db_config['password']}@{db_config['host']}:{db_config['port']}/book_market"
    engine = sqlalchemy.create_engine(DSN)
    print('Объект engine создан')

except Exception:
    raise Exception("Вы где-то ошиблись! Создание ENGINE невозможно")

create_tables(engine)

Session = sessionmaker(bind=engine)
session = Session()

with open('tests_data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

for record in data:
    model = {
        'publisher': Publisher,
        'shop': Shop,
        'book': Book,
        'stock': Stock,
        'sale': Sale,
    }[record.get('model')]
    session.add(model(id=record.get('pk'), **record.get('fields')))
session.commit()

find_publisher = input('Введите идентификатор издателя:')
f_p = session.query(Publisher).filter(Publisher.id == int(find_publisher)).first()
if f_p is None:
    print('Идентификатор не найден')
else:
    results = session.query(
        Book.title,
        Shop.name,
        Sale.price,
        Sale.date_sale,
        Sale.count
    ).join(Publisher, Book.publisher) \
        .join(Stock, Stock.id_book == Book.id) \
        .join(Shop, Shop.id == Stock.id_shop) \
        .join(Sale, Sale.id_stock == Stock.id) \
        .filter(Publisher.id == int(find_publisher)).all()

    for title, shop, price, date, count in results:
        print(f'{title} | {shop} | {price} | {date} | {count}')




session.close()

