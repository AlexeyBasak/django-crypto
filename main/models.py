from django.db import models
from django.utils.text import slugify
from django.utils import timezone


class Cryptosystem(models.Model):
    name = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="Название криптосистемы"
    )
    slug = models.SlugField(
        max_length=100,
        unique=True,
        blank=True,
        verbose_name="URL-метка (slug)"
    )
    description = models.TextField(
        blank=True,
        null=True,
        verbose_name="Описание (опционально)"
    )

    class Meta:
        verbose_name = "Криптосистема"
        verbose_name_plural = "Криптосистемы"
        ordering = ['name']
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Operation(models.Model):
    cryptosystem = models.ForeignKey(
        Cryptosystem,
        on_delete=models.PROTECT, 
        verbose_name="Криптосистема"
    )
    input_data = models.TextField(verbose_name="Входные данные")
    output_data = models.TextField(verbose_name="Результат операции")
    executed_at = models.DateTimeField(
        default=timezone.now,
        verbose_name="Время выполнения",
        db_index=True  # ← добавлен индекс
    )

    class Meta:
        verbose_name = "Операция"
        verbose_name_plural = "Операции"
        ordering = ['-executed_at']

    def __str__(self):
        return f"{self.cryptosystem.name} — {self.executed_at.strftime('%Y-%m-%d %H:%M:%S')}"