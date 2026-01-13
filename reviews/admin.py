from django.contrib import admin

from .models import Review


# Register your models here.
@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = (
        'productID',
        'userID',
        'rating',
        'comment',
        'created_at',
    )
    list_filter = (
        'rating',
        'created_at',
    )
    search_fields = (
        'productID__title',
        'userID__username',
        'comment',
    )