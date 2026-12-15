from django.db import models


class GuestbookEntry(models.Model):
    full_name = models.CharField('ФИО', max_length=200)
    email = models.EmailField('Email')
    text = models.TextField('Текст отзыва')
    is_checked = models.BooleanField('Проверено', default=False)

    class Meta:
        verbose_name = 'Запись в книге отзывов'
        verbose_name_plural = 'Записи в книге отзывов'
        ordering = ['-id']

    def __str__(self):
        return self.full_name
