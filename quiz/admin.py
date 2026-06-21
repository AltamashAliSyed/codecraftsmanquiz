from django.contrib import admin

# Register your models here.
from .models import Question,Week,QuizResult

admin.site.register(Question)

admin.site.register(Week)

admin.site.register(QuizResult)