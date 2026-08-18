import pytest
from app import Bun

class TestBun:
    """Тесты для класса Bun"""
    
    @pytest.mark.parametrize("name, price", [
        ("black bun", 100),
        ("white bun", 200),
        ("red bun", 300),
        ("", 0.0),  # Пустое имя
        ("special bun", 150.50)  # Дробная цена
    ])
    def test_bun_creation(self, name, price):
        """Тест создания булочки с параметризацией"""
        bun = Bun(name, price)
        assert bun.get_name() == name
        assert bun.get_price() == price
    
    def test_bun_str_representation(self):
        """Тест строкового представления"""
        bun = Bun("black bun", 100)
        expected = "Bun(name=black bun, price=100)"
        assert str(bun) == expected