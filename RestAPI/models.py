from django.db import models

# Create your models here.
class Projects(models.Model):
    imgPath = models.URLField()
    title = models.CharField(max_length=30)
    isBlog = models.BooleanField()
    description = models.TextField()
    ghLink = models.URLField()
    demoLink = models.URLField()


    def __str__(self):
        return self.title


