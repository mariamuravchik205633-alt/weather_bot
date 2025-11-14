# project/tests/test_logic.py
from app.logic import is_valid_age
import pytest


class TestIsValidAge:
    
    @pytest.mark.parametrize("age,expected", [
        # Валидные возраста
        (1, True),
        (50, True),
        (119, True),
        (25, True),
        (75, True),
        (100, True),
        
        # Невалидные возраста
        (0, False),
        (120, False),
        (-1, False),
        (-100, False),
        (121, False),
        (150, False),
        (1000, False),
    ])
    def test_is_valid_age(self, age, expected):
        """Тестирование валидации возраста"""
        result = is_valid_age(age)
        assert result == expected