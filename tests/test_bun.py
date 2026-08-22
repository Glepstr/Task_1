import pytest
from app import Bun

class TestBun:
    """Тесты для класса Bun"""
    
    @pytest.mark.parametrize("name, price", [
        ("black bun", 100),
        ("white bun", 200),
        ("red bun", 300),
        ("", 0.0),
        ("special bun", 150.50)
    ])
    def test_bun_get_name_returns_correct_name(self, name, price):
        """Тест метода get_name() - должен возвращать имя булочки"""
        bun = Bun(name, price)
        result = bun.get_name()
        assert result == name
    
    @pytest.mark.parametrize("name, price", [
        ("black bun", 100),
        ("white bun", 200),
        ("red bun", 300),
        ("", 0.0),
        ("special bun", 150.50)
    ])
    def test_bun_get_price_returns_correct_price(self, name, price):
        """Тест метода get_price() - должен возвращать цену булочки"""
        bun = Bun(name, price)
        result = bun.get_price()
        assert result == price
    
    def test_bun_str_returns_correct_representation(self):
        """Тест метода __str__() - должен возвращать строковое представление"""
        bun = Bun("black bun", 100)
        result = str(bun)
        expected = "Bun(name=black bun, price=100)"
        assert result == expected
    
    def test_bun_name_immutable(self):
        """Тест неизменяемости имени - нельзя изменить напрямую"""
        bun = Bun("test", 100)
        with pytest.raises(AttributeError):
            bun.name = "new name"
    
    def test_bun_price_immutable(self):
        """Тест неизменяемости цены - нельзя изменить напрямую"""
        bun = Bun("test", 100)
        with pytest.raises(AttributeError):
            bun.price = 200