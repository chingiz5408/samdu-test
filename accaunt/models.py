from django.db import models
from django.contrib.auth.models import AbstractUser

class UserRole(models.TextChoices):
    STUDENT = "student", "Student"
    TEACHER = "teacher", "Teacher"
    ADMIN = "admin", "Admin"


class Subject(models.Model):
    name=models.CharField(max_length=100)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name="Fan"
        verbose_name_plural="Fanlar"

class Student(models.Model):
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    identification_number = models.CharField(max_length=20, unique=True, help_text="Talabaning identifikatsiya raqami")

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    class Meta:
        verbose_name = "O'quvchi"
        verbose_name_plural = "O'quvchilar"

class Teacher(AbstractUser):
    class Role(models.TextChoices):
        ADMIN = 'admin', 'Admin'
        TEACHER = 'teacher', 'Ustoz'
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, blank=True, null=True)
    REQUIRED_FIELDS = ['email']
    first_name = models.CharField(max_length=150, blank=True)
    last_name = models.CharField(max_length=150, blank=True)
    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.TEACHER  
    )
    account_unique_id = models.CharField(
        max_length=7,
        unique=True,
        null=True,
        blank=True,
        help_text="7‑digit account unique identifier for student login.",
    )
    phone_number = models.CharField(max_length=20, blank=True)
    bio = models.TextField(blank=True)
    location = models.CharField(max_length=100, blank=True, null=True)
    profile_image = models.ImageField(upload_to='profiles/', blank=True, null=True)
    groups = models.ManyToManyField(
        'auth.Group',
        related_name='teacher_set',
        blank=True
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='teacher_set',
        blank=True
    )
    @property
    def is_admin(self):
        return self.role == self.Role.ADMIN

    @property  
    def is_teacher(self):
        return self.role == self.Role.TEACHER

    def __str__(self):
        return f"{self.username}"
    class Meta:
        verbose_name = "Ustoz"
        verbose_name_plural = "Ustozlar"

class TelegramUser(models.Model):
    telegram_id = models.BigIntegerField(unique=True)
    username = models.CharField(max_length=255, null=True, blank=True)
    first_name = models.CharField(max_length=255, null=True, blank=True)
    last_name = models.CharField(max_length=255, null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.telegram_id)