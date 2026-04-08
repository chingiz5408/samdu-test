from django.urls import path
from .views import *



app_name="test_app"

urlpatterns=[
    path('import/',import_test,name="import_test"),
    path('create/',create_test,name="create_test"),
    path('start/<int:test_id>/',start_test,name="start_test"),
    path('stop_test/<int:test_id>/',stop_test,name="stop_test"),
    path('test_detail/<int:test_id>/',test_detail,name="test_detail"),
    path('question_detail/<int:question_id>/',question_detail,name="question_detail"),
    path('edit_question/<int:question_id>/',edit_question,name="edit_question"),
    path('delete_question/<int:question_id>/',delete_question,name="delete_question"),
    path('activate_test/<int:test_id>/',activate_test,name="activate_test"),
    path('deactivate_test/<int:test_id>/',deactivate_test,name="deactivate_test"),
]