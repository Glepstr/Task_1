from typing import List, Optional
from .bun import Bun
from .ingredient import Ingredient, IngredientType

class Database:
    """Класс базы данных с ингредиентами и булочками"""
    
    def __init__(self):
        self._buns: List[Bun] = []
        self._ingredients: List[Ingredient] = []
        self._available_buns = {
            "black bun": 100,
            "white bun": 200,
            "red bun": 300
        }
        self._available_ingredients = {
            "hot sauce": (IngredientType.SAUCE, 100),
            "sour cream": (IngredientType.SAUCE, 200),
            "chili sauce": (IngredientType.SAUCE, 300),
            "cutlet": (IngredientType.FILLING, 100),
            "dinosaur": (IngredientType.FILLING, 200),
            "sausage": (IngredientType.FILLING, 300)
        }
        self._init_data()
    
    def _init_data(self) -> None:
        """Инициализирует тестовые данные"""
        for name, price in self._available_buns.items():
            self._buns.append(Bun(name, price))
        
        for name, (type_, price) in self._available_ingredients.items():
            self._ingredients.append(Ingredient(type_, name, price))
    
    def available_buns(self) -> List[Bun]:
        """Возвращает список доступных булочек"""
        return self._buns.copy()
    
    def available_ingredients(self) -> List[Ingredient]:
        """Возвращает список доступных ингредиентов"""
        return self._ingredients.copy()
    
    def get_bun_by_name(self, name: str) -> Optional[Bun]:
        """Находит булочку по названию"""
        for bun in self._buns:
            if bun.get_name() == name:
                return bun
        return None
    
    def get_ingredient_by_name(self, name: str) -> Optional[Ingredient]:
        """Находит ингредиент по названию"""
        for ingredient in self._ingredients:
            if ingredient.get_name() == name:
                return ingredient
        return None
    
    def add_bun(self, name: str, price: float) -> None:
        """Добавляет новую булочку"""
        self._buns.append(Bun(name, price))
        self._available_buns[name] = price
    
    def add_ingredient(self, name: str, type_: IngredientType, price: float) -> None:
        """Добавляет новый ингредиент"""
        self._ingredients.append(Ingredient(type_, name, price))
        self._available_ingredients[name] = (type_, price)