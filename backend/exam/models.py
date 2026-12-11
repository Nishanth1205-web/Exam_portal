from django.db import models
from django.conf import settings
from django.utils import timezone
# Create your models here.
class Exam(models.Model):
    title=models.CharField(max_length=100)
    description=models.TextField(max_length=500)
    duration= models.PositiveIntegerField(default=60)
    created_at=models.DateTimeField(auto_now_add=True)
    is_active=models.BooleanField(default=True)

    def __str__(self):
        return self.title

class Questions(models.Model):
    questions=models.Choices(
        ('Mcq','MCQ'),
        ('text','TEXT')
    )
    exam=models.ForeignKey(
        Exam,
        related_name="questions",
        on_delete=models.CASCADE
    )
    order=models.PositiveIntegerField(default=1)
    text=models.TextField()
    questions_type=models.CharField(
        max_length=10,
        choices='questions',
        default='Mcq'
    )
    marks=models.DecimalField(max_digits=5, default=1)

    class Meta:
        ordering=['order','id']

    def __str__(self):
        return {self.Exam.title}

class QuestionOptions(models.Model):
    questions=models.ForeignKey(
        Questions,
        related_name='Options',
        on_delete=models.CASCADE
    )
    text=models.CharField(max_length=500)
    is_correct=models.BooleanField(default=False)

    def __str__(self):
        return f"{self.questions.id},{self.text}"

class ExamAttempts(models.Model):
    status=models.Choices(
        "IN_PROCESS","in_process"
        "SUBMITTED","submitted"
        "EXPIRY", "expiry"
    )
    exam=models.ForeignKey(Exam,
        related_name="attempts",
        on_delete=models.CASCADE       
    )
    student=models.ForeignKey(
        settings.Auth_Model_User,
        related_name="ExamAttempts",
        on_delete=models.CASCADE
    )


