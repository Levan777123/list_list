from django.contrib import admin
from .models import Post, Profile, Tag, Comment
admin.site.register(Post)
admin.site.register(Profile)
admin.site.register(Tag)
admin.site.register(Comment)