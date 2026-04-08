from django.db import models
from accaunt.models import Teacher
from accaunt.models import Subject

class Test(models.Model):
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    duration_minutes = models.IntegerField(default=30)
    is_active = models.BooleanField(default=False)
    is_begin=models.BooleanField(default=False)
    idintifire=models.CharField(max_length=5,unique=True,null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    class Meta:
        ordering = ['-created_at']

class Question(models.Model):
    test = models.ForeignKey(Test, on_delete=models.CASCADE, related_name='questions')
    text = models.TextField()
    option_a = models.CharField(max_length=300)
    option_b = models.CharField(max_length=300)
    option_c = models.CharField(max_length=300)
    option_d = models.CharField(max_length=300)
    correct_answer = models.CharField(max_length=1, choices=[
        ('A', 'A'), ('B', 'B'), ('C', 'C'), ('D', 'D')
    ])

    def __str__(self):
        return self.text
    
    class Meta:
        unique_together = ('test', 'text')

class Result_store(models.Model):
    test=models.ForeignKey(Test,on_delete=models.CASCADE)
    start_time=models.DateTimeField(auto_now_add=True)
    end_time=models.DateTimeField(auto_now=True)