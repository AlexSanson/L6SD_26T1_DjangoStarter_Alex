from django.contrib import admin
from .models import Description, Post


class DescriptionInline(admin.TabularInline):
    model = Description
    extra = 1
    fields = ["choice_text", "likes"]
    readonly_fields = ["likes"]

class PostAdmin(admin.ModelAdmin):
    fieldsets = [
        (None, {'fields': ['question_text']}),
        ("Date information", {"fields": ["pub_date"]}),
    ]
    inlines = [DescriptionInline]

admin.site.register(Post, PostAdmin)
