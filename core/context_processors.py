from .models import FontSettings, SiteSettings, WebsiteSection


def site(request):
    try:
        font_settings = FontSettings.load()
        return {
            "site_settings": SiteSettings.load(),
            "font_settings": font_settings,
            "website_sections": {
                f"{section.page}_{section.key}": section
                for section in WebsiteSection.objects.all()
            },
        }
    except Exception:  # e.g. before migrations have run
        return {}
