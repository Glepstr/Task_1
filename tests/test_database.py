import pytest
from unittest.mock import patch
from app import Database, Bun, Ingredient, IngredientType

class TestDatabase:
    """Тесты для класса Database"""
    
    def setup_method(self):
        """Подготовка данных для каждого теста"""
        self.db = Database()
    
    def test_initialization(self):
        """Тест инициализации базы данных"""
        assert len(self.db.available_buns()) > 0
        assert len(self.db.available_ingredients()) > 0
    
    def test_available_buns(self):
        """Тест получения списка булочек"""
        buns = self.db.available_buns()
        assert len(buns) == 3  # black, white, red bun
        assert all(isinstance(bun, Bun) for bun in buns)
    
    def test_available_ingredients(self):
        """Тест получения списка ингредиентов"""
        ingredients = self.db.available_ingredients()
        assert len(ingredients) == 6  # 3 sauces + 3 fillings
        assert all(isinstance(ing, Ingredient) for ing in ingredients)
    
    @pytest.mark.parametrize("name, expected_price", [
        ("black bun", 100),
        ("white bun", 200),
        ("red bun", 300)
    ])
    def test_get_bun_by_name(self, name, expected_price):
        """Тест поиска булочки по названию с параметризацией"""
        bun = self.db.get_bun_by_name(name)
        assert bun is not None
        assert bun.get_name() == name
        assert bun.get_price() == expected_price
    
    def test_get_bun_by_name_not_found(self):
        """Тест поиска несуществующей булочки"""
        bun = self.db.get_bun_by_name("non_existent")
        assert bun is None
    
    @pytest.mark.parametrize("name, expected_type, expected_price", [
        ("hot sauce", IngredientType.SAUCE, 100),
        ("sour cream", IngredientType.SAUCE, 200),
        ("chili sauce", IngredientType.SAUCE, 300),
        ("cutlet", IngredientType.FILLING, 100),
        ("dinosaur", IngredientType.FILLING, 200),
        ("sausage", IngredientType.FILLING, 300)
    ])
    def test_get_ingredient_by_name(self, name, expected_type, expected_price):
        """Тест поиска ингредиента по названию с параметризацией"""
        ingredient = self.db.get_ingredient_by_name(name)
        assert ingredient is not None
        assert ingredient.get_name() == name
        assert ingredient.get_type() == expected_type
        assert ingredient.get_price() == expected_price
    
    def test_get_ingredient_by_name_not_found(self):
        """Тест поиска несуществующего ингредиента"""
        ingredient = self.db.get_ingredient_by_name("non_existent")
        assert ingredient is None
    
    def test_add_bun(self):
        """Тест добавления новой булочки"""
        self.db.add_bun("test bun", 400)
        
        buns = self.db.available_buns()
        assert len(buns) == 4
        
        bun = self.db.get_bun_by_name("test bun")
        assert bun is not None
        assert bun.get_price() == 400
    
    def test_add_ingredient(self):
        """Тест добавления нового ингредиента"""
        self.db.add_ingredient("test sauce", IngredientType.SAUCE, 150)
        
        ingredients = self.db.available_ingredients()
        assert len(ingredients) == 7
        
        ingredient = self.db.get_ingredient_by_name("test sauce")
        assert ingredient is not None
        assert ingredient.get_type() == IngredientType.SAUCE
        assert ingredient.get_price() == 150
    
    @patch('app.database.Database._init_data')
    def test_database_initialization_mock(self, mock_init):
        """Тест инициализации БД с моком"""
        db = Database()
        mock_init.assert_called_once()