from typing import List, Optional
from .bun import Bun
from .ingredient import Ingredient, IngredientType

class Burger:
    """Класс бургера для заказа"""
    
    def __init__(self):
        self.bun: Optional[Bun] = None
        self.ingredients: List[Ingredient] = []
    
    def set_buns(self, bun: Bun) -> None:
        """Устанавливает булочку для бургера"""
        self.bun = bun
    
    def add_ingredient(self, ingredient: Ingredient) -> None:
        """Добавляет ингредиент в бургер"""
        self.ingredients.append(ingredient)
    
    def remove_ingredient(self, index: int) -> Optional[Ingredient]:
        """Удаляет ингредиент по индексу"""
        if 0 <= index < len(self.ingredients):
            return self.ingredients.pop(index)
        return None
    
    def move_ingredient(self, from_index: int, to_index: int) -> bool:
        """Перемещает ингредиент с одной позиции на другую"""
        if not (0 <= from_index < len(self.ingredients) and 
                0 <= to_index < len(self.ingredients)):
            return False
        
        ingredient = self.ingredients.pop(from_index)
        self.ingredients.insert(to_index, ingredient)
        return True
    
    def get_price(self) -> float:
        """Возвращает общую цену бургера"""
        if not self.bun:
            return 0.0
        
        total = self.bun.get_price() * 2  # Две половинки булочки
        
        for ingredient in self.ingredients:
            total += ingredient.get_price()
        
        return round(total, 2)
    
    def get_receipt(self) -> str:
        """Возвращает чек заказа"""
        if not self.bun:
            return "Бургер без булочки!"
        
        lines = [
            f"(==== {self.bun.get_name()} ====)"
        ]
        
        # Добавляем ингредиенты
        for ingredient in self.ingredients:
            if ingredient.get_type() == IngredientType.SAUCE:
                lines.append(f"= sauce {ingredient.get_name()} =")
            else:
                lines.append(f"= filling {ingredient.get_name()} =")
        
        lines.append(f"(==== {self.bun.get_name()} ====)")
        lines.append("")
        lines.append(f"Price: {self.get_price()}")
        
        return "\n".join(lines)