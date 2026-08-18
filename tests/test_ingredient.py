import pytest
from app import Ingredient, IngredientType

class TestIngredient:
    """Тесты для класса Ingredient"""
    
    @pytest.mark.parametrize("type_, name, price", [
        (IngredientType.SAUCE, "hot sauce", 100),
        (IngredientType.SAUCE, "sour cream", 200),
        (IngredientType.FILLING, "cutlet", 100),
        (IngredientType.FILLING, "dinosaur", 200),
        (IngredientType.SAUCE, "", 0.0),  # Пустое имя
        (IngredientType.FILLING, "test", 150.50)  # Дробная цена
    ])
    def test_ingredient_creation(self, type_, name, price):
        """Тест создания ингредиента с параметризацией"""
        ingredient = Ingredient(type_, name, price)
        assert ingredient.get_type() == type_
        assert ingredient.get_name() == name
        assert ingredient.get_price() == price
    
    def test_ingredient_str_representation(self):
        """Тест строкового представления"""
        ingredient = Ingredient(IngredientType.SAUCE, "hot sauce", 100)
        expected = "Ingredient(type=sauce, name=hot sauce, price=100)"
        assert str(ingredient) == expected
    
    def test_ingredient_type_enum(self):
        """Тест перечисления типов ингредиентов"""
        assert IngredientType.SAUCE.value == "sauce"
        assert IngredientType.FILLING.value == "filling"
    
    @pytest.mark.parametrize("type_, expected_value", [
        (IngredientType.SAUCE, "sauce"),
        (IngredientType.FILLING, "filling")
    ])
    def test_ingredient_type_values(self, type_, expected_value):
        """Тест значений перечисления с параметризацией"""
        assert type_.value == expected_value