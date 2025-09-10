
from unittest.mock import Mock
from praktikum.ingredient import Ingredient
from data import Data

class TestBurger:

    # тест проверяет, что булочка добавляется в бургер.
    def test_set_buns_in_burger(self,burger, mock_bun):
        burger.set_buns(mock_bun)
        assert burger.bun == mock_bun

    # тест проверяет, ингридиент добавляется в бургер.
    def test_add_ingredient_in_burger(self, burger, mock_ingredient):
        burger.add_ingredient(mock_ingredient)
        assert mock_ingredient in burger.ingredients

    # тест проверяет, что ингридиент удаляется из бургера по его индексу.
    def test_dell_ingredient_in_burger(self, burger, mock_ingredient):
        burger.add_ingredient(mock_ingredient)
        burger.remove_ingredient(0)
        assert mock_ingredient not in burger.ingredients

    # тест проверяет, что ингридиент перемещается в  бургере.
    def test_move_ingredient(self, burger):
        ingredient_1 = Mock(spec=Ingredient)
        ingredient_2 = Mock(spec=Ingredient)
        burger.add_ingredient (ingredient_1)
        burger.add_ingredient (ingredient_2)
        burger.move_ingredient(1,0)
        assert burger.ingredients[0] == ingredient_2
        assert burger.ingredients[1] == ingredient_1

    # тест проверяет финальную стоимость бургера
    def test_get_price_burger(self, burger,mock_bun,mock_ingredient,burger_final_price):
        mock_bun.get_price.return_value = Data.bun_price
        mock_ingredient.get_price.return_value = Data.sauce_price
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)
        assert burger.get_price() == burger_final_price

# тест проверяет рецепт бургера
    def test_get_receipt_burger(self, burger,mock_bun,mock_ingredient,burger_final_price):
        mock_bun.get_price.return_value = Data.bun_price
        mock_ingredient.get_price.return_value = Data.sauce_price
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)
        expected_receipt = (f"(==== {Data.bun_name} ====)\n"
                           f"= {Data.sauce_type} {Data.sauce_name} =\n"
                           f"(==== {Data.bun_name} ====)\n\n"
                           f"Price: {burger_final_price}")
        assert burger.get_receipt() == expected_receipt