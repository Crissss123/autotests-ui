import pytest
from _pytest.fixtures import SubRequest


@pytest.mark.parametrize("number", [1,2,3,4])
def test_parametrization(number ):
    assert number > 1


@pytest.mark.parametrize("number, expected", [(1,1),(2,3),(4,4)])
def test_parametrization1(number, expected):
    assert number > expected


@pytest.fixture(params=["chromium", "webkit", "firefox"])
def browser(request: SubRequest) -> str:
    return request.param

@pytest.mark.parametrize(
    "phone_number",
    ["+70000000011", "+70000000022", "+70000000033"],
    ids=[
        "User with money on bank account",
        "User without money on bank account",
        "User with operations on bank account"
    ]
)
def test_identifiers(phone_number: str):
    pass

# Словарь пользователей: номер телефона — ключ, описание — значение
users = {
    "+70000000011": "User with money on bank account",
    "+70000000022": "User without money on bank account",
    "+70000000033": "User with operations on bank account"
}

@pytest.mark.parametrize(
    "phone_number",
    users.keys(),  # Передаем список номеров телефонов
    ids=lambda phone_number: f"{phone_number}: {users[phone_number]}"  # Генерируем идентификаторы динамически
)
def test_identifiers(phone_number: str):
    pass
