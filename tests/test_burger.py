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
    
    def test_burger_initialization(self):
        """Тест инициализации бургера"""
        assert self.burger.bun is None
        assert len(self.burger.ingredients) == 0
    
    def test_set_buns(self):
        """Тест установки булочки"""
        self.burger.set_buns(self.bun)
        assert self.burger.bun == self.bun
    
    def test_add_ingredient(self):
        """Тест добавления ингредиента"""
        self.burger.add_ingredient(self.ingredient1)
        assert len(self.burger.ingredients) == 1
        assert self.burger.ingredients[0] == self.ingredient1
    
    def test_remove_ingredient_valid_index(self):
        """Тест удаления ингредиента по валидному индексу"""
        self.burger.add_ingredient(self.ingredient1)
        self.burger.add_ingredient(self.ingredient2)
        
        removed = self.burger.remove_ingredient(0)
        assert removed == self.ingredient1
        assert len(self.burger.ingredients) == 1
        assert self.burger.ingredients[0] == self.ingredient2
    
    def test_remove_ingredient_invalid_index(self):
        """Тест удаления ингредиента по невалидному индексу"""
        result = self.burger.remove_ingredient(5)
        assert result is None
    
    def test_move_ingredient_valid(self):
        """Тест перемещения ингредиента"""
        self.burger.add_ingredient(self.ingredient1)
        self.burger.add_ingredient(self.ingredient2)
        
        result = self.burger.move_ingredient(0, 1)
        assert result is True
        assert self.burger.ingredients[0] == self.ingredient2
        assert self.burger.ingredients[1] == self.ingredient1
    
    def test_move_ingredient_invalid(self):
        """Тест перемещения с невалидными индексами"""
        self.burger.add_ingredient(self.ingredient1)
        
        # Невалидные индексы
        assert self.burger.move_ingredient(0, 5) is False
        assert self.burger.move_ingredient(5, 0) is False
        assert self.burger.move_ingredient(-1, 0) is False
    
    def test_get_price_without_bun(self):
        """Тест получения цены без булочки"""
        assert self.burger.get_price() == 0.0
    
    def test_get_price_with_bun_only(self):
        """Тест получения цены только с булочкой"""
        self.burger.set_buns(self.bun)
        expected_price = self.bun.get_price() * 2  # Две половинки
        assert self.burger.get_price() == expected_price
    
    def test_get_price_with_ingredients(self):
        """Тест получения цены с ингредиентами"""
        self.burger.set_buns(self.bun)
        self.burger.add_ingredient(self.ingredient1)
        self.burger.add_ingredient(self.ingredient2)
        
        expected_price = (self.bun.get_price() * 2 + 
                         self.ingredient1.get_price() + 
                         self.ingredient2.get_price())
        assert self.burger.get_price() == expected_price
    
    def test_get_receipt_without_bun(self):
        """Тест получения чека без булочки"""
        receipt = self.burger.get_receipt()
        assert receipt == "Бургер без булочки!"
    
    def test_get_receipt_with_bun_and_ingredients(self):
        """Тест получения чека с булочкой и ингредиентами"""
        self.burger.set_buns(self.bun)
        self.burger.add_ingredient(self.ingredient1)
        self.burger.add_ingredient(self.ingredient2)
        
        receipt = self.burger.get_receipt()
        
        # Проверяем наличие всех элементов
        assert "(==== black bun ====)" in receipt
        assert "= sauce hot sauce =" in receipt
        assert "= filling cutlet =" in receipt
        assert f"Price: {self.burger.get_price()}" in receipt
    
    @patch('app.burger.Burger.get_price')
    def test_get_receipt_with_mock_price(self, mock_get_price):
        """Тест чека с мокированием цены"""
        mock_get_price.return_value = 500.0
        
        self.burger.set_buns(self.bun)
        self.burger.add_ingredient(self.ingredient1)
        
        receipt = self.burger.get_receipt()
        assert "Price: 500.0" in receipt
        mock_get_price.assert_called_once()