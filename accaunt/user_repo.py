# app_name/repositories/teacher_repository.py
from django.db.models import Q
from .models import Teacher  # app_name o'rniga sizning app nomingiz

class TeacherRepository:
    """Repository for Teacher model."""

    @staticmethod
    def get_by_id(teacher_id: int) -> Teacher | None:
        """ID bo'yicha Teacher olish."""
        try:
            return Teacher.objects.get(id=teacher_id)
        except Teacher.DoesNotExist:
            return None

    @staticmethod
    def is_teacher(user: Teacher) -> bool:
        """Teacher ekanligini tekshirish."""
        try:
            return user.is_teacher
        except:
            return False    
    
    @staticmethod
    def get_by_username(username: str) -> Teacher | None:
        """Username bo'yicha Teacher olish."""
        try:
            return Teacher.objects.get(username=username)
        except Teacher.DoesNotExist:
            return None

    @staticmethod
    def get_by_account_unique_id(account_unique_id: str) -> Teacher | None:
        """7-raqamli account_unique_id bo'yicha olish (student emas, agar kerak bo'lsa)."""
        try:
            return Teacher.objects.get(account_unique_id=account_unique_id)
        except Teacher.DoesNotExist:
            return None

    @staticmethod
    def get_all_teachers() -> list[Teacher]:
        """Barcha ustozlarni olish."""
        return Teacher.objects.filter(role=Teacher.Role.TEACHER)

    @staticmethod
    def get_all_admins() -> list[Teacher]:
        """Barcha adminlarni olish."""
        return Teacher.objects.filter(role=Teacher.Role.ADMIN)

    @staticmethod
    def search_by_name(name: str) -> list[Teacher]:
        """Ism yoki familiya bo'yicha qidirish."""
        return Teacher.objects.filter(
            Q(first_name__icontains=name) | Q(last_name__icontains=name)
        )

    @staticmethod
    def create_teacher(username: str, email: str, password: str, **kwargs) -> Teacher:
        """Yangi ustoz yaratish."""
        teacher = Teacher.objects.create_user(
            username=username,
            email=email,
            password=password,
            **kwargs
        )
        return teacher

    @staticmethod
    def update_teacher(teacher_id: int, **kwargs) -> Teacher | None:
        """Ustoz ma'lumotlarini yangilash."""
        teacher = TeacherRepository.get_by_id(teacher_id)
        if not teacher:
            return None
        for key, value in kwargs.items():
            setattr(teacher, key, value)
        teacher.save()
        return teacher

    @staticmethod
    def delete_teacher(teacher_id: int) -> bool:
        """Ustozni o'chirish."""
        teacher = TeacherRepository.get_by_id(teacher_id)
        if not teacher:
            return False
        teacher.delete()
        return True