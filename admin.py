from django.contrib import admin

class MyAdminSite(admin.AdminSite):
    def get_app_list(self, request, app_label=None):
        app_dict = self._build_app_dict(request, app_label)
        app_list = sorted(app_dict.values(), key=lambda x: x['name'].lower())

        # Agar foydalanuvchi tizimga kirmagan bo'lsa (anonim bo'lsa)
        if not request.user.is_authenticated:
            return []

        # Superuser bo'lmaganlar uchun filtrlash
        if not request.user.is_superuser:
            # Yashirilishi kerak bo'lgan app nomlari (kichik harflarda)
            hidden_apps = ['auth', 'django_celery_beat', 'sessions']
            
            # Faqat ro'yxatda bo'lmagan app'larni qoldiramiz
            app_list = [app for app in app_list if app['app_label'] not in hidden_apps]

        return app_list

# Admin saytni yangi klass bilan almashtirish (agar ishlatilayotgan bo'lsa)
# admin.site = MyAdminSite()
