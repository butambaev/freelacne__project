from django.db import models
from django.utils import timezone

class Post(models.Model):
    title = models.CharField("Название проекта", max_length=200)
    content = models.TextField("Описание проекта")
    author = models.CharField("Автор", max_length=100)
    created_at = models.DateTimeField("Дата создания", default=timezone.now)

    def __str__(self):
        return self.title

