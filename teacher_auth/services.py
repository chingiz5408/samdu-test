
from dataclasses import dataclass

from django.contrib.auth import login as django_login
from django.http import HttpRequest
from accaunt.user_repo import TeacherRepository
from accaunt.models import UserRole


class InvalidCredentials(Exception):
    """Raised when identifier/password pair is invalid."""


class InactiveUser(Exception):
    """Raised when the user is inactive."""



@dataclass
class AuthService:
    user_repo: TeacherRepository | None = None

    def __post_init__(self) -> None:
        if self.user_repo is None:
            self.user_repo = TeacherRepository()

    def login_as_teacher(self, request: HttpRequest, *, username: str, password: str):
        """Oddiy username orqali login."""
        user = self.user_repo.get_by_username(username)
        if self.user_repo.is_teacher(user):
            return self._authenticate_user(request, user=user, password=password)
        return None

    def login_as_student(self, request: HttpRequest, *, account_unique_id: str, password: str):
        user = self.user_repo.get_student_by_account_unique_id(account_unique_id)
        return self._authenticate_user(request, user=user, password=password)

    def _authenticate_user(self, request: HttpRequest, *, user, password: str):
        from django.contrib.auth import get_user_model

        User = get_user_model()

        if user is None or not isinstance(user, User):
            raise InvalidCredentials("Invalid credentials.")

        if not user.check_password(password):
            raise InvalidCredentials("Invalid credentials.")

        if not user.is_active:
            raise InactiveUser("User is inactive.")

        django_login(request, user)
        return user

