from enum import Enum

class IngredientType(Enum):
    SAUCE = "sauce"
    FILLING = "filling"

class Ingredient:
    """Класс ингредиента для бургера"""
    
    def __init__(self, ingredient_type: IngredientType, name: str, price: float):
        self.type = ingredient_type
        self.name = name
        self.price = price
    
    def get_type(self) -> IngredientType:
        """Возвращает тип ингредиента"""
        return self.type
    
    def get_name(self) -> str:
        """Возвращает название ингредиента"""
        return self.name
    
    def get_price(self) -> float:
        """Возвращает цену ингредиента"""
        return self.price
    
    def __str__(self) -> str:
        return f"Ingredient(type={self.type.value}, name={self.name}, price={self.price})"