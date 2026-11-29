from django.db import migrations


def fill_missing_copy(apps, schema_editor):
    Section = apps.get_model("core", "WebsiteSection")
    defaults = {
        ("home", "times"): {
            "sunday_day": "Sun", "sunday_title": "Worship Service", "sunday_body": "10am (HQ, Luton, Coventry, London, Abuja) · Northampton 4pm",
            "tuesday_day": "Tue", "tuesday_title": "Bible Study", "tuesday_body": "7:00 PM · Luton in person",
            "thursday_day": "Thurs", "thursday_title": "Bible Study", "thursday_body": "7:00 PM · HQ and other campuses online",
            "friday_day": "Fri", "friday_title": "Cell", "friday_body": "6:30–7:30 PM · Across various campuses and postcodes",
        },
        ("home", "intro"): {
            "gather_title": "Gather", "gather_body": "Worship, prayer and teaching every week.",
            "grow_title": "Grow", "grow_body": "Small groups and ministries to help you grow in faith.",
            "go_title": "Go", "go_body": "Serve the city and share the good news.",
        },
        ("about", "story"): {
            "history": "KP Global began as a small gathering and has grown into a church family across several campuses and online. Our name and our flame remind us of the same thing: a faith that is alive, warm and meant to be shared.",
            "community": "On any Sunday you will find families, students, singles and seniors worshipping side by side. We are not perfect people, we are people who have found grace and want to pass it on.",
        },
    }
    for identity, values in defaults.items():
        section = Section.objects.filter(page=identity[0], key=identity[1]).first()
        if section:
            content = dict(section.content or {})
            for key, value in values.items():
                content.setdefault(key, value)
            section.content = content
            section.save(update_fields=["content"])


class Migration(migrations.Migration):
    dependencies = [("core", "0002_website_content_and_fonts")]
    operations = [migrations.RunPython(fill_missing_copy, migrations.RunPython.noop)]
