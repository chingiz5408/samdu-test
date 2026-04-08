from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('admin/',admin.site.urls),
    path('accaunt/',include('accaunt.urls',namespace='accaunt')),
    path('tests/', include('tests_app.urls', namespace='test_app')),
    path('teacher_auth/', include('teacher_auth.urls', namespace='teacher_auth')),
]
