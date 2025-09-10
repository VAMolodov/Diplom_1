import pytest
from data import Data
from unittest.mock import Mock
from praktikum.burger import Burger
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient

@pytest.fixture
def burger ():
    return Burger()


@pytest.fixture
def mock_bun():# Создает мок-объект булочки с заданным именем.
    bun = Mock(spec=Bun)
    bun.get_name.return_value = Data.bun_name
    bun.get_price.return_value = Data.bun_price
    return bun

@pytest.fixture
def mock_ingredient():# Создает мок-объект ингридиента.
    ingredient = Mock(spec=Ingredient)
    ingredient.get_name.return_value = Data.sauce_name
    ingredient.get_type.return_value = Data.sauce_type
    ingredient.get_price.return_value = Data.sauce_price
    return ingredient

@pytest.fixture
def burger_final_price():# Вычисляем финальную цену бургера
    return (Data.bun_price*2 + Data.sauce_price) 
