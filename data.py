class OrderData:
    BASE_ORDER_BODY = {
        "firstName": "Наруто",
        "lastName": "Узумаки",
        "address": "Коноха, 142 апт.",
        "metroStation": 4,
        "phone": "+7 800 355 35 35",
        "rentTime": 5,
        "deliveryDate": "2026-12-25",
        "comment": "Саске, вернись в Коноху"
    }

    COLOR_VARIANTS = [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ]

class ResponseMessages:
    COURIER_CREATED = {"ok": True}
    COURIER_DUPLICATE = "Этот логин уже используется. Попробуйте другой."
    COURIER_NOT_ENOUGH_DATA = "Недостаточно данных для создания учетной записи"
    LOGIN_NOT_ENOUGH_DATA = "Недостаточно данных для входа"
    LOGIN_NOT_FOUND = "Учетная запись не найдена"
