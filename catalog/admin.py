from django.contrib import admin

from .models import Album, Artist, Genre, Playlist, Track

admin.site.register(Genre)
admin.site.register(Artist)
admin.site.register(Album)
admin.site.register(Track)
admin.site.register(Playlist)
