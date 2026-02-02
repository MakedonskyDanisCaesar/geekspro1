from django.db import models


class School(models.Model):
    title = models.CharField(max_length=120, verbose_name="Название школы")
    description = models.TextField(verbose_name="Описание")

    class Meta:
        verbose_name = "Школа"
        verbose_name_plural = "Школа"

    def __str__(self):
        return self.title


class SchoolFeature(models.Model):
    school = models.ForeignKey(
        School,
        related_name="features",
        on_delete=models.CASCADE
    )
    title = models.CharField(max_length=200, verbose_name="Заголовок")
    description = models.TextField(verbose_name="Описание")

    class Meta:
        verbose_name = "Преимущество школы"
        verbose_name_plural = "Преимущества школы"

    def __str__(self):
        return self.title


class SchoolImage(models.Model):
    school = models.ForeignKey(
        School,
        related_name="images",
        on_delete=models.CASCADE
    )
    image = models.ImageField(upload_to="school/")

    class Meta:
        verbose_name = "Фото школы"
        verbose_name_plural = "Фото школы"
