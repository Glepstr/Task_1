class Bun:
    """Класс булочки для бургера"""
    
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price
    
    def get_name(self) -> str:
        """Возвращает название булочки"""
        return self.name
    
    def get_price(self) -> float:
        """Возвращает цену булочки"""
        return self.price
    
    def __str__(self) -> str:
        return f"Bun(name={self.name}, price={self.price})"