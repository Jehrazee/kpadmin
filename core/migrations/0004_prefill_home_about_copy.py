from django.db import migrations


COPY_DEFAULTS = {
    ("home", "hero"): {
        "primary_cta": "Plan a visit", "secondary_cta": "Watch the latest sermon",
        "next_event_label": "Next event", "no_events_label": "No upcoming events scheduled",
    },
    ("home", "sermons"): {
        "all_link": "All sermons", "empty_text": "Sermons will appear here soon.", "empty_link": "Visit the sermons page",
    },
    ("home", "events"): {"all_link": "See all events", "empty_text": "No upcoming events yet. Check back soon."},
    ("home", "devotional"): {"caption": "Today’s devotional", "read_link": "Read today’s devotional"},
    ("home", "wisdom"): {"author": "Gentle Donald", "author_title": "Lead Pastor, King's Portal Global"},
    ("home", "ministries"): {
        "all_link": "All ministries", "read_link": "Read more", "empty_title": "Explore our ministries",
        "empty_text": "There is a place for you to belong and serve. Visit the ministries page to learn more.",
        "empty_link": "View ministries",
    },
    ("home", "praise"): {
        "all_link": "Read more praise reports", "empty_text": "Praise reports will appear here once they are shared.",
    },
    ("home", "locations"): {
        "body": "{count} branch{plural} to welcome you. Find service times and directions for the one closest to you.",
        "location_link": "Find a location", "contact_link": "Contact us", "all_link": "View all locations",
    },
    ("home", "giving"): {"cta": "Give now"},
    ("about", "leaders"): {"empty_text": "Our leaders will be introduced here soon."},
    ("about", "visit"): {"cta": "Plan a visit"},
}


def prefill_copy(apps, schema_editor):
    Section = apps.get_model("core", "WebsiteSection")
    for (page, key), defaults in COPY_DEFAULTS.items():
        section = Section.objects.filter(page=page, key=key).first()
        if not section:
            continue
        content = dict(section.content or {})
        for field, value in defaults.items():
            content.setdefault(field, value)
        section.content = content
        section.save(update_fields=["content"])


class Migration(migrations.Migration):
    dependencies = [("core", "0003_seed_page_copy_defaults")]
    operations = [migrations.RunPython(prefill_copy, migrations.RunPython.noop)]
