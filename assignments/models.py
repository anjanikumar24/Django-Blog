from django.db import models

# Create your models here.
class About(models.Model):
    about_title = models.CharField(max_length=25)
    about_description = models.TextField(max_length=255)

    def __str__(self):
        return self.about_title
    
class Social(models.Model):
    social_name = models.TextField(max_length=25)
    social_link = models.URLField(max_length=100)

    def __str__(self):
        return self.social_name