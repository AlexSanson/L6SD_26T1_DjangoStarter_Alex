from django.db import models

class Post(models.Model):
    title = models.CharField(max_length=200)
    pub_date = models.DateTimeField("date published", auto_now_add=True)

    def __str__(self):
        return self.title


class Description(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    description_text = models.CharField(max_length=200)
    likes = models.IntegerField(default=0)
