from django.db import models
from django.contrib.auth.models import User

class Post(models.Model):
    title = models.CharField(max_length=100)
    pub_date = models.DateTimeField("date published", auto_now_add=True)

    def __str__(self):
        return self.title


class Description(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    description_text = models.CharField(max_length=1000)
    likes = models.IntegerField(default=0)
    liked_by = models.ManyToManyField(User, blank=True, related_name="liked_descriptions")