from django.db import models

# Create your models here.
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE)

    instagram_username = models.CharField(max_length=100,unique=True)

    profile_pic = models.ImageField(
        upload_to="profiles/",
        blank = True,
        null = True
    )

    def __str__(self):
        return self.instagram_username