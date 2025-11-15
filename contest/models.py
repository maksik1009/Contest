from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.urls import reverse
from django.contrib.auth import get_user_model

from .validators import real_title

User = get_user_model()


class Tag(models.Model):
    tag = models.CharField('Тег', max_length=20)

    class Meta:
        verbose_name = 'теги'
        verbose_name_plural = 'Тег'

    def __str__(self):
        return self.tag


class Contest(models.Model):
    title = models.CharField(
        verbose_name='Название',
        max_length=255,
        validators=(real_title,)
    )
    description = models.TextField(verbose_name='Описание')
    price = models.IntegerField(
        verbose_name='Цена',
        validators=[MinValueValidator(10), MaxValueValidator(100)],
        help_text='Рекомендованная розничная цена',
    )
    comment = models.TextField(verbose_name='Комментарий', blank=True)
    author = models.ForeignKey(
        User, verbose_name='Автор записи', on_delete=models.CASCADE, null=True
    )

    image = models.ImageField(
        verbose_name='Фото',
        upload_to='contest',
        blank=True
    )

    tags = models.ManyToManyField(
        Tag,
        verbose_name='Теги',
        blank=True,
        help_text='Удерживайте Ctrl для выбора нескольких вариантов'
    )

    class Meta:
        verbose_name = 'контесты'
        verbose_name_plural = 'Контест'

    def get_absolute_url(self):
        return reverse('contest:detail', kwargs={'pk': self.pk})

    def __str__(self):
        return self.title


class Congratulation(models.Model):
    text = models.TextField('Текст поздравления')
    contest = models.ForeignKey(
        Contest,
        on_delete=models.CASCADE,
        related_name='congratulations',
    )
    created_at = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
    )

    class Meta:
        ordering = ('created_at',)
