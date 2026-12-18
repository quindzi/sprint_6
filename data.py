from datetime import date, timedelta


def future_date(days: int) -> str:
    return (date.today() + timedelta(days=days)).strftime("%d.%m.%Y")


ORDER_DATA_1 = {
    "name": "Алиса",
    "surname": "Хлебникова",
    "address": "ул. Пушкина, д. 1",
    "metro": "Комсомольская",
    "phone": "+79991234455",
    "date": future_date(3),
    "period": "сутки",
    "colors": ["black"],
    "comment": "Позвоните за час",
}

ORDER_DATA_2 = {
    "name": "Сергей",
    "surname": "Муковнин",
    "address": "Ленинский пр-т, д. 42, кв. 15",
    "metro": "Сокольники",
    "phone": "+79316661122",
    "date": future_date(5),
    "period": "двое суток",
    "colors": ["black", "grey"],
    "comment": "Оставьте у подъезда",
}