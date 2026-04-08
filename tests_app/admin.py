from django.contrib import admin
from django.core.exceptions import ValidationError
from unfold.admin import ModelAdmin

from .models import Test, Question


@admin.register(Test)
class TestAdmin(ModelAdmin):
    list_display = ("title", "teacher", "duration_minutes", "is_active")
    list_filter = ("is_active",)
    search_fields = ("title",)
    ordering = ("-created_at",)


@admin.register(Question)
class QuestionAdmin(ModelAdmin):
    list_display = ("text", "test", "correct_answer")
    list_filter = ("test",)
    search_fields = ("text",)

    # 🔒 Admin orqali duplicate saqlanishini oldini oladi
    def save_model(self, request, obj, form, change):
        if Question.objects.filter(test=obj.test, text=obj.text).exclude(id=obj.id).exists():
            raise ValidationError("Bu savol ushbu testda allaqachon mavjud!")
        super().save_model(request, obj, form, change)