from django.conf import settings
from django.db import models


class Genre(models.Model):
    """Музичний жанр."""

    name = models.CharField("Назва", max_length=100, unique=True)
    slug = models.SlugField("Адреса (slug)", unique=True)
    description = models.TextField("Опис", blank=True)
    is_active = models.BooleanField("Показувати на сайті", default=True)
    created_at = models.DateTimeField("Створено", auto_now_add=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "жанр"
        verbose_name_plural = "жанри"

    def __str__(self) -> str:
        return self.name


class Artist(models.Model):
    """Виконавець або гурт."""

    name = models.CharField("Ім'я / назва гурту", max_length=150)
    country = models.CharField("Країна", max_length=80, blank=True)
    formed_year = models.PositiveSmallIntegerField("Рік заснування", null=True, blank=True)
    bio = models.TextField("Біографія", blank=True)
    website = models.URLField("Сайт", blank=True)
    genres = models.ManyToManyField(Genre, related_name="artists", blank=True, verbose_name="Жанри")

    class Meta:
        ordering = ["name"]
        verbose_name = "виконавець"
        verbose_name_plural = "виконавці"

    def __str__(self) -> str:
        return self.name


class Album(models.Model):
    """Альбом виконавця."""

    title = models.CharField("Назва", max_length=200)
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE, related_name="albums", verbose_name="Виконавець")
    genre = models.ForeignKey(Genre, on_delete=models.SET_NULL, null=True, blank=True,
                              related_name="albums", verbose_name="Жанр")
    release_date = models.DateField("Дата виходу", null=True, blank=True)
    label = models.CharField("Лейбл", max_length=120, blank=True)
    cover = models.ImageField("Обкладинка", upload_to="covers/", blank=True)

    class Meta:
        ordering = ["-release_date", "title"]
        verbose_name = "альбом"
        verbose_name_plural = "альбоми"

    def __str__(self) -> str:
        return f"{self.artist} — {self.title}"


class Track(models.Model):
    """Трек на альбомі."""

    title = models.CharField("Назва", max_length=200)
    album = models.ForeignKey(Album, on_delete=models.CASCADE, related_name="tracks", verbose_name="Альбом")
    number = models.PositiveSmallIntegerField("Номер на альбомі", default=1)
    duration_seconds = models.PositiveIntegerField("Тривалість, с", default=0)
    is_explicit = models.BooleanField("Нецензурна лексика", default=False)
    plays_count = models.PositiveIntegerField("Прослуховувань", default=0)

    class Meta:
        ordering = ["album", "number"]
        verbose_name = "трек"
        verbose_name_plural = "треки"

    def __str__(self) -> str:
        return self.title


class Playlist(models.Model):
    """Плейлист користувача."""

    name = models.CharField("Назва", max_length=150)
    description = models.TextField("Опис", blank=True)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
                              related_name="playlists", verbose_name="Власник")
    tracks = models.ManyToManyField(Track, related_name="playlists", blank=True, verbose_name="Треки")
    is_public = models.BooleanField("Публічний", default=True)
    created_at = models.DateTimeField("Створено", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "плейлист"
        verbose_name_plural = "плейлисти"

    def __str__(self) -> str:
        return self.name
