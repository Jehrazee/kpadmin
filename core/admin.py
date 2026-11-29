from django.contrib import admin

from .models import FontSettings, SiteSettings, WebsiteSection

admin.site.register(SiteSettings)
admin.site.register(FontSettings)


@admin.register(WebsiteSection)
class WebsiteSectionAdmin(admin.ModelAdmin):
    list_display = ("label", "page", "is_visible", "updated_at")
    list_filter = ("page", "is_visible")
    search_fields = ("label", "key")
