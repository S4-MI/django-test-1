from django.db import models

class Todo(models.Model):
    title = models.CharField(verbose_name='title', max_length=200)
    description = models.TextField(verbose_name='description', blank=True)
    completed = models.BooleanField(verbose_name='completed', default=False)
    created_at = models.DateTimeField(verbose_name='created_at', auto_now_add=True)
    updated_at = models.DateTimeField(verbose_name='updated_at', auto_now=True)

    class Meta:
        verbose_name = 'todo'
        verbose_name_plural = 'todos'

    def __str__(self):
        return self.title
    