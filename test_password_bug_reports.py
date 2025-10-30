"""
Баг-репорты для тестирования пароля. 
"""
import pytest


class BuggyPasswordSystem:
    """Система с багами для демонстрации"""

    @staticmethod
    def register_user(username, password, confirmation):
        """Регистрация с известными багами"""
        errors = []

        # БАГ: Не проверяется минимальная длина
        if not password:
            errors.append("Пароль не может быть пустым")

        # БАГ: Не проверяются простые пароли
        # БАГ: Не проверяется совпадение с логином

        if password != confirmation:
            errors.append("Пароли не совпадают")

        return len(errors) == 0, errors


class TestBugReports:
    """Документированные баг-репорты"""

    def test_bug_short_password_accepted(self):
        """
        БАГ: Система принимает пароль короче 8 символов
        Серьезность: Critical
        Шаги воспроизведения:
        1. Зарегистрировать пользователя с паролем "Short1!" (7 символов)
        2. Система принимает пароль
        Ожидаемый результат: должна быть ошибка
        Фактический результат: пароль принимается
        """
        result, errors = BuggyPasswordSystem.register_user("test", "Short1!", "Short1!")

        # Проверяем, что система НЕПРАВИЛЬНО принимает короткий пароль
        assert result == True, "БАГ: Система должна отклонять короткие пароли, но принимает"
        # Дополнительная проверка: нет ошибок в списке errors
        assert len(errors) == 0, "БАГ: Должна быть ошибка о коротком пароле"

    def test_bug_common_password_accepted(self):
        """
        БАГ: Система принимает простые пароли
        Серьезность: Major
        """
        result, errors = BuggyPasswordSystem.register_user("test", "password", "password")

        # Проверяем, что система НЕПРАВИЛЬНО принимает простой пароль
        assert result == True, "БАГ: Система должна отклонять простые пароли, но принимает"
        assert len(errors) == 0, "БАГ: Должна быть ошибка о простом пароле"

    def test_bug_password_matches_username(self):
        """
        БАГ: Пароль совпадает с логином
        Серьезность: Major
        """
        result, errors = BuggyPasswordSystem.register_user("ivan", "ivan", "ivan")

        # Проверяем, что система НЕПРАВИЛЬНО принимает пароль=логин
        assert result == True, "БАГ: Система должна отклонять пароль, совпадающий с логином"
        assert len(errors) == 0, "БАГ: Должна быть ошибка о совпадении пароля и логина"


class TestFixedBugs:
    """Тесты после исправления багов"""

    class FixedPasswordSystem:
        """Исправленная система"""

        @staticmethod
        def register_user(username, password, confirmation):
            """Регистрация с исправлениями"""
            errors = []

            # Проверка минимальной длины
            if len(password) < 8:
                errors.append("Пароль должен содержать минимум 8 символов")

            # Проверка простых паролей
            common_passwords = ["password", "123456", "qwerty"]
            if password.lower() in common_passwords:
                errors.append("Пароль слишком простой")

            # Проверка совпадения с логином
            if password.lower() == username.lower():
                errors.append("Пароль не должен совпадать с логином")

            # Проверка подтверждения
            if password != confirmation:
                errors.append("Пароли не совпадают")

            return len(errors) == 0, errors

    def test_short_password_rejected(self):
        """Короткий пароль отклоняется исправленной системой"""
        result, errors = self.FixedPasswordSystem.register_user("test", "Short1!", "Short1!")
        assert result == False
        assert "минимум 8 символов" in str(errors)

    def test_common_password_rejected(self):
        """Простой пароль отклоняется исправленной системой"""
        result, errors = self.FixedPasswordSystem.register_user("test", "password", "password")
        assert result == False
        assert "слишком простой" in str(errors)

    def test_password_matches_username_rejected(self):
        """Пароль, совпадающий с логином, отклоняется"""
        result, errors = self.FixedPasswordSystem.register_user("ivan", "ivan", "ivan")
        assert result == False
        assert "не должен совпадать с логином" in str(errors)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])