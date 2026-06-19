from django.db import models


class Note(models.Model):
    title = models.CharField('Заголовок', max_length=100)
    text = models.TextField('Текст', blank=True)
    created_at = models.DateTimeField('Создано', auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Заметка'
        verbose_name_plural = 'Заметки'

    def __str__(self):
        return self.title
