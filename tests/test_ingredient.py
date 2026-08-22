import pytest
from app import Ingredient, IngredientType

class TestIngredient:
    """Тесты для класса Ingredient"""
    
    @pytest.mark.parametrize("type_, name, price", [
        (IngredientType.SAUCE, "hot sauce", 100),
        (IngredientType.SAUCE, "sour cream", 200),
        (IngredientType.FILLING, "cutlet", 100),
        (IngredientType.FILLING, "dinosaur", 200),
        (IngredientType.SAUCE, "", 0.0),
        (IngredientType.FILLING, "test", 150.50)
    ])
    def test_ingredient_get_type_returns_correct_type(self, type_, name, price):
        """Тест метода get_type() - должен возвращать тип ингредиента"""
        ingredient = Ingredient(type_, name, price)
        result = ingredient.get_type()
        assert result == type_
    
    @pytest.mark.parametrize("type_, name, price", [
        (IngredientType.SAUCE, "hot sauce", 100),
        (IngredientType.SAUCE, "sour cream", 200),
        (IngredientType.FILLING, "cutlet", 100),
        (IngredientType.FILLING, "dinosaur", 200),
        (IngredientType.SAUCE, "", 0.0),
        (IngredientType.FILLING, "test", 150.50)
    ])
    def test_ingredient_get_name_returns_correct_name(self, type_, name, price):
        """Тест метода get_name() - должен возвращать название ингредиента"""
        ingredient = Ingredient(type_, name, price)
        result = ingredient.get_name()
        assert result == name
    
    @pytest.mark.parametrize("type_, name, price", [
        (IngredientType.SAUCE, "hot sauce", 100),
        (IngredientType.SAUCE, "sour cream", 200),
        (IngredientType.FILLING, "cutlet", 100),
        (IngredientType.FILLING, "dinosaur", 200),
        (IngredientType.SAUCE, "", 0.0),
        (IngredientType.FILLING, "test", 150.50)
    ])
    def test_ingredient_get_price_returns_correct_price(self, type_, name, price):
        """Тест метода get_price() - должен возвращать цену ингредиента"""
        ingredient = Ingredient(type_, name, price)
        result = ingredient.get_price()
        assert result == price
    
    def test_ingredient_str_returns_correct_representation(self):
        """Тест метода __str__() - должен возвращать строковое представление"""
        ingredient = Ingredient(IngredientType.SAUCE, "hot sauce", 100)
        result = str(ingredient)
        expected = "Ingredient(type=sauce, name=hot sauce, price=100)"
        assert result == expected
    
    def test_ingredient_type_sauce_has_correct_value(self):
        """Тест значения перечисления SAUCE"""
        assert IngredientType.SAUCE.value == "sauce"
    
    def test_ingredient_type_filling_has_correct_value(self):
        """Тест значения перечисления FILLING"""
        assert IngredientType.FILLING.value == "filling"