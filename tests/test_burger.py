import pytest
from unittest.mock import patch
from app import Burger, Bun, Ingredient, IngredientType

class TestBurger:
    """Тесты для класса Burger"""
    
    def setup_method(self):
        """Подготовка данных для каждого теста"""
        self.burger = Burger()
        self.bun = Bun("black bun", 100)
        self.ingredient1 = Ingredient(IngredientType.SAUCE, "hot sauce", 100)
        self.ingredient2 = Ingredient(IngredientType.FILLING, "cutlet", 200)
    
    def test_set_buns_sets_bun_correctly(self):
        """Тест метода set_buns() - должен устанавливать булочку"""
        # Выполняем действие
        self.burger.set_buns(self.bun)
        
        # Проверяем результат через геттер (get_price)
        price = self.burger.get_price()
        expected_price = self.bun.get_price() * 2
        assert price == expected_price
    
    def test_add_ingredient_adds_ingredient_to_burger(self):
        """Тест метода add_ingredient() - должен добавлять ингредиент"""
        # Добавляем булочку и ингредиент
        self.burger.set_buns(self.bun)
        self.burger.add_ingredient(self.ingredient1)
        
        # Проверяем результат через get_price()
        expected_price = self.bun.get_price() * 2 + self.ingredient1.get_price()
        assert self.burger.get_price() == expected_price
    
    def test_add_multiple_ingredients_increases_price(self):
        """Тест добавления нескольких ингредиентов - цена должна увеличиваться"""
        self.burger.set_buns(self.bun)
        initial_price = self.burger.get_price()
        
        self.burger.add_ingredient(self.ingredient1)
        price_after_first = self.burger.get_price()
        
        self.burger.add_ingredient(self.ingredient2)
        price_after_second = self.burger.get_price()
        
        assert price_after_first > initial_price
        assert price_after_second > price_after_first
    
    def test_remove_ingredient_removes_by_index(self):
        """Тест метода remove_ingredient() - должен удалять ингредиент по индексу"""
        # Подготовка: добавляем булочку и ингредиенты
        self.burger.set_buns(self.bun)
        self.burger.add_ingredient(self.ingredient1)
        self.burger.add_ingredient(self.ingredient2)
        price_before = self.burger.get_price()
        
        # Выполняем удаление
        removed = self.burger.remove_ingredient(0)
        
        # Проверяем результат
        assert removed == self.ingredient1
        price_after = self.burger.get_price()
        expected_price = price_before - self.ingredient1.get_price()
        assert price_after == expected_price
    
    def test_remove_ingredient_returns_none_for_invalid_index(self):
        """Тест метода remove_ingredient() - должен возвращать None при невалидном индексе"""
        result = self.burger.remove_ingredient(5)
        assert result is None
    
    def test_move_ingredient_changes_order_and_price_unchanged(self):
        """Тест метода move_ingredient() - должен менять порядок, цена не меняется"""
        # Подготовка
        self.burger.set_buns(self.bun)
        self.burger.add_ingredient(self.ingredient1)
        self.burger.add_ingredient(self.ingredient2)
        price_before = self.burger.get_price()
        
        # Перемещаем
        result = self.burger.move_ingredient(0, 1)
        
        # Проверяем результат
        assert result is True
        price_after = self.burger.get_price()
        assert price_after == price_before
    
    def test_move_ingredient_returns_false_for_invalid_index(self):
        """Тест метода move_ingredient() - должен возвращать False при невалидных индексах"""
        self.burger.add_ingredient(self.ingredient1)
        
        assert self.burger.move_ingredient(0, 5) is False
        assert self.burger.move_ingredient(5, 0) is False
        assert self.burger.move_ingredient(-1, 0) is False
    
    def test_get_price_returns_zero_without_bun(self):
        """Тест метода get_price() - должен возвращать 0 без булочки"""
        price = self.burger.get_price()
        assert price == 0.0
    
    def test_get_price_returns_bun_price_without_ingredients(self):
        """Тест метода get_price() - цена булочки * 2 без ингредиентов"""
        self.burger.set_buns(self.bun)
        price = self.burger.get_price()
        expected_price = self.bun.get_price() * 2
        assert price == expected_price
    
    def test_get_price_increases_with_ingredients(self):
        """Тест метода get_price() - цена увеличивается с каждым ингредиентом"""
        self.burger.set_buns(self.bun)
        price_without = self.burger.get_price()
        
        self.burger.add_ingredient(self.ingredient1)
        price_with_one = self.burger.get_price()
        
        assert price_with_one == price_without + self.ingredient1.get_price()
    
    def test_get_receipt_returns_error_without_bun(self):
        """Тест метода get_receipt() - возвращает сообщение об ошибке без булочки"""
        receipt = self.burger.get_receipt()
        assert receipt == "Бургер без булочки!"
    
    def test_get_receipt_contains_bun_name(self):
        """Тест метода get_receipt() - чек содержит название булочки"""
        self.burger.set_buns(self.bun)
        receipt = self.burger.get_receipt()
        assert "(==== black bun ====)" in receipt
    
    def test_get_receipt_contains_ingredient_names(self):
        """Тест метода get_receipt() - чек содержит названия ингредиентов"""
        self.burger.set_buns(self.bun)
        self.burger.add_ingredient(self.ingredient1)
        self.burger.add_ingredient(self.ingredient2)
        
        receipt = self.burger.get_receipt()
        assert "= sauce hot sauce =" in receipt
        assert "= filling cutlet =" in receipt
    
    def test_get_receipt_contains_total_price(self):
        """Тест метода get_receipt() - чек содержит общую цену"""
        self.burger.set_buns(self.bun)
        self.burger.add_ingredient(self.ingredient1)
        
        receipt = self.burger.get_receipt()
        assert f"Price: {self.burger.get_price()}" in receipt
    
    @patch('app.burger.Burger.get_price')
    def test_get_receipt_uses_get_price_method(self, mock_get_price):
        """Тест метода get_receipt() - должен использовать get_price() для цены"""
        mock_get_price.return_value = 500.0
        
        self.burger.set_buns(self.bun)
        self.burger.add_ingredient(self.ingredient1)
        
        receipt = self.burger.get_receipt()
        assert "Price: 500.0" in receipt
        mock_get_price.assert_called_once()