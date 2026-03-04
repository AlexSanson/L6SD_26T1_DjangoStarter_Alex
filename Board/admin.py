from django import forms
from django.contrib import admin
from .models import Description, Post


class PostAdminForm(forms.ModelForm):
    description_text = forms.CharField(
        max_length=1000,
        required=True,
        widget=forms.Textarea(
            attrs={
                "rows": 12,
                "cols": 120,
                "style": "width: 100%; max-width: 100%;",
            }
        ),
    )

    class Meta:
        model = Post
        fields = ["title"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.pk:
            description = self.instance.description_set.order_by("id").first()
            if description:
                self.fields["description_text"].initial = description.description_text


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    form = PostAdminForm
    fieldsets = [
        (None, {"fields": ["title", "description_text"]}),
        ("Date information", {"fields": ["pub_date"]}),
    ]
    readonly_fields = ["pub_date"]

    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)
        Description.objects.update_or_create(
            post=obj,
            defaults={"description_text": form.cleaned_data["description_text"].strip()},
        )
