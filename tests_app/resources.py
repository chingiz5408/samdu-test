from import_export import resources, fields
from import_export.widgets import ForeignKeyWidget
from .models import Test, Question
from accaunt.models import Subject


class QuestionResource(resources.ModelResource):

    def __init__(self, current_user=None, **kwargs):
        super().__init__(**kwargs)
        self.current_user = current_user

    test = fields.Field(column_name='test', attribute='test',
                        widget=ForeignKeyWidget(Test, field='title'))

    class Meta:
        model = Question
        fields = ['id', 'test', 'text', 'option_a', 'option_b', 'option_c', 'option_d', 'correct_answer']
        import_id_fields = ['id']

    def before_import_row(self, row, **kwargs):
        test_title = row.get('test')
        subject_name = row.get('test_subject')
        duration = row.get('duration_minutes', 30)

        if test_title:
            subject, _ = Subject.objects.get_or_create(name=subject_name)
            Test.objects.get_or_create(
                title=test_title,
                defaults={
                    'teacher': self.current_user,
                    'subject': subject,
                    'duration_minutes': int(duration) if duration else 30,
                    'is_active': False,
                }
            )