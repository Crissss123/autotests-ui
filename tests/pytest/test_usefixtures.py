import pytest

@pytest.fixture

def clear_books_database():
    print("[FIXTURE] Удаляет базу данных")

@pytest.fixture
def fill_books_database():
    print("[FIXTURE]")