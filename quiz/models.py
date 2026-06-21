from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Week(models.Model):

    title = models.CharField(max_length=100)

    def __str__(self):
        return self.title
    

class Question(models.Model):
    week = models.ForeignKey(
        Week,
        on_delete=models.CASCADE
    )

    question =  models.TextField()

    option1 = models.CharField(max_length=200)
    option2 = models.CharField(max_length=200)
    option3 = models.CharField(max_length=200)
    option4 = models.CharField(max_length=200)

    correct_answer = models.CharField(
        max_length=200
    )

    explanation = models.TextField()

    def __str__(self):
        return self.question
    

class QuizResult(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    week = models.ForeignKey(
        Week,
        on_delete=models.CASCADE
    )

    score = models.IntegerField()
    total = models.IntegerField()

    completed_at = models.DateTimeField(
        auto_now_add=True
    )