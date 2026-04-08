from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from unfold.admin import ModelAdmin
from .models import Subject, Teacher, Student

@admin.register(Subject)
class SubjectAdmin(ModelAdmin):
    list_display = ['id', 'name']
    search_fields = ['name']

@admin.register(Student)
class StudentAdmin(ModelAdmin):
    list_display = ['identification_number', 'first_name', 'last_name']
    search_fields = ['identification_number', 'first_name', 'last_name']

@admin.register(Teacher)
class TeacherAdmin(BaseUserAdmin, ModelAdmin):
    model = Teacher
    list_display = ('username', 'email', 'role', 'subject', 'is_staff')
    list_filter = ('role', 'subject', 'is_staff', 'is_superuser')
    
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal info', {'fields': ('first_name', 'last_name', 'email', 'subject', 'role')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )

    # Yangi foydalanuvchi qo'shish oynasi (parolni 2 marta so'raydi va heshlaydi)
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        (None, {'fields': ('email', 'role', 'subject', 'is_staff')}),
    )
