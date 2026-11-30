from django.db import models

class BoardGame(models.Model):
    rank = models.PositiveIntegerField(unique=True, verbose_name="Місце в топі")
    title = models.CharField(max_length=200, verbose_name="Назва гри")
    slug = models.SlugField(unique=True, verbose_name="URL-ідентифікатор")
    year = models.PositiveIntegerField(verbose_name="Рік випуску")
    min_players = models.PositiveSmallIntegerField(verbose_name="Мін. гравців")
    max_players = models.PositiveSmallIntegerField(verbose_name="Макс. гравців")
    play_time = models.CharField(max_length=50, verbose_name="Час партії")
    weight = models.DecimalField(max_digits=3, decimal_places=2, verbose_name="Складність (1-5)")
    bgg_rating = models.DecimalField(max_digits=3, decimal_places=2, verbose_name="Рейтинг BGG")
    designer = models.CharField(max_length=200, blank=True, verbose_name="Автор(и)")
    mechanics = models.CharField(max_length=255, blank=True, verbose_name="Механіки")
    image = models.ImageField(upload_to="games/", blank=True, null=True, verbose_name="Фото гри")
    image_url = models.URLField(blank=True, verbose_name="Зовнішнє посилання на фото (запасне)")
    short_description = models.TextField(verbose_name="Короткий опис (для картки)")
    full_description = models.TextField(verbose_name="Детальний опис (для сторінки гри)")
    bgg_url = models.URLField(blank=True, verbose_name="Сторінка на BoardGameGeek")

    class Meta:
        ordering = ["rank"]
        verbose_name = "Настільна гра"
        verbose_name_plural = "Настільні ігри"

    def __str__(self):
        return f"#{self.rank} {self.title}"

    @property
    def get_image(self):
        if self.image:
            return self.image.url
        return self.image_url