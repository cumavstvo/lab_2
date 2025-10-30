"""
Тестирование пароля для формы регистрации Google.
Запуск: pytest test_password_scenarios.py -v 
"""
import pytest


class PasswordValidator:
    """Валидатор пароля по правилам Google"""

    @staticmethod
    def validate_password(password, username=None):
        """Валидация пароля по критериям Google"""
        errors = []

        if not password:
            return False, ["Пароль не может быть пустым"]

        if len(password) < 8:
            errors.append("Минимум 8 символов")

        if password.lower() in ['password', '12345678', 'qwerty']:
            errors.append("Слишком простой пароль")

        if username and password.lower() == username.lower():
            errors.append("Пароль не должен совпадать с логином")

        return len(errors) == 0, errors

    @staticmethod
    def validate_confirmation(password, confirmation):
        """Проверка совпадения паролей"""
        if not confirmation:
            return False, ["Подтверждение не может быть пустым"]
        if password != confirmation:
            return False, ["Пароли не совпадают"]
        return True, []


class TestPasswordScenarios:
    """Основные сценарии тестирования"""

    def test_valid_password_and_confirmation(self):
        """Сценарий 1: Валидные данные"""
        password = "MyStr0ng!Pa$$"
        confirmation = "MyStr0ng!Pa$$"

        is_valid_pass, pass_errors = PasswordValidator.validate_password(password)
        is_valid_confirm, confirm_errors = PasswordValidator.validate_confirmation(password, confirmation)

        assert is_valid_pass == True
        assert is_valid_confirm == True

    def test_invalid_password_valid_confirmation(self):
        """Сценарий 2: Невалидный пароль"""
        password = "Short1!"  # 7 символов
        confirmation = "Short1!"

        is_valid_pass, pass_errors = PasswordValidator.validate_password(password)

        assert is_valid_pass == False
        assert "8 символов" in pass_errors[0]

    def test_valid_password_invalid_confirmation(self):
        """Сценарий 3: Несовпадающее подтверждение"""
        password = "ValidPass123!"
        confirmation = "WrongPass123!"

        is_valid_confirm, confirm_errors = PasswordValidator.validate_confirmation(password, confirmation)

        assert is_valid_confirm == False
        assert "не совпадают" in confirm_errors[0]


class TestBoundaryValues:
    """Граничные значения"""

    @pytest.mark.parametrize("password,expected", [
        ("A1b2c3d!", True),    # 8 символов - валидно
        ("A1b2c3d", False),    # 7 символов - невалидно
        ("P"*100, True),       # Длинный пароль - валидно
    ])
    def test_password_length(self, password, expected):
        """Тест границ длины пароля"""
        is_valid, _ = PasswordValidator.validate_password(password)
        assert is_valid == expected

    @pytest.mark.parametrize("password,confirmation,expected", [
        ("MyPass123!", "MyPass123!", True),   # Совпадение
        ("MyPass123!", "MyPass124!", False),  # Разные пароли
        ("MyPass123!", "", False),            # Пустое подтверждение
    ])
    def test_confirmation_boundaries(self, password, confirmation, expected):
        """Тест границ подтверждения"""
        is_valid, _ = PasswordValidator.validate_confirmation(password, confirmation)
        assert is_valid == expected


class TestEquivalenceClasses:
    """Классы эквивалентности"""

    def test_valid_strong_password(self):
        """Валидный КЭ: Сложный пароль"""
        is_valid, errors = PasswordValidator.validate_password("MyStr0ng!Pa$$")
        assert is_valid == True

    def test_invalid_short_password(self):
        """Невалидный КЭ: Короткий пароль"""
        is_valid, errors = PasswordValidator.validate_password("Short1!")
        assert is_valid == False

    def test_invalid_common_password(self):
        """Невалидный КЭ: Простой пароль"""
        is_valid, errors = PasswordValidator.validate_password("password")
        assert is_valid == False

    def test_invalid_empty_password(self):
        """Невалидный КЭ: Пустой пароль"""
        is_valid, errors = PasswordValidator.validate_password("")
        assert is_valid == False


class TestChecklist:
    """Чек-лист тестирования"""

    def test_strong_password_accepted(self):
        """Сложный пароль принимается"""
        result = PasswordValidator.validate_password("MyStr0ng!Pa$$")
        assert result[0] == True

    def test_short_password_rejected(self):
        """Короткий пароль отклоняется"""
        result = PasswordValidator.validate_password("Short1!")
        assert result[0] == False

    def test_matching_confirmation_accepted(self):
        """Совпадающее подтверждение принимается"""
        result = PasswordValidator.validate_confirmation("Pass123!", "Pass123!")
        assert result[0] == True


if __name__ == "__main__":
    pytest.main([__file__, "-v"])