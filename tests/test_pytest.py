import pytest


def test_first_try():
    print("Hello World!")


class TestUserLigin:
    def test_1(self):
        ...

    def test_2(self):
        ...


def test_assert_positive_case():  # Новый тест, которые проверяет положительный кейс
    assert (2 + 2) == 4  # Ожидается, что тест пройдет


@pytest.mark.xfail(reason="This test fails")
def test_assert_negative_case():  # Новый тест, которые проверяет негативный кейс
    assert (2 + 2) == 5  # Тут должна быть ошибка
