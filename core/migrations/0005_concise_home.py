"""Concise homepage: section rows for the new blocks, and new hero copy where the seeded copy is untouched."""
from django.db import migrations

# Only replaced when the stored value is still exactly what an earlier migration seeded,
# so anything already edited in Settings → Website content is left alone.
HERO_SEEDED = {
    "title": ("Come as you are. Leave on fire.", "Centre for Exploits."),
    "subtitle": (
        "KP Global is a church family that loves God, loves people, and makes room for everyone. "
        "Join us this Sunday, in person or online.",
        "Where potentials are discovered, developed and deployed.",
    ),
    "secondary_cta": ("Watch the latest sermon", "Watch the latest service"),
}

NEW_SECTIONS = [
    ("identity", "Moving words (who we are)", {
        "word_1": "Identity in Christ", "word_2": "Grace", "word_3": "New creation", "word_4": "Authority",
    }),
    ("gracegang", "Grace Gang", {
        "title": "We are the Grace Gang.",
        "subtitle": "Bringing the Gospel of Grace around the nations of the world.",
        "link": "Evangelism",
        "item_1_title": "Evangelism",
        "item_1_body": "Taking the good news of grace beyond our walls, into our cities and out to the nations.",
        "item_2_title": "Follow-up",
        "item_2_body": "When someone visits or gives their life to Christ, we reach out and walk with them.",
        "item_3_title": "Discipleship",
        "item_3_body": "Growing in the Word together, on Sundays and in cell groups through the week.",
        "item_4_title": "Gifts",
        "item_4_body": "Discovering the gifts God has placed in every believer, then cultivating and releasing them.",
    }),
    ("gallery", "Campus photos (5 per campus)", {
        "title": "Across our campuses", "subtitle": "Recent moments from each campus.", "link": "Full gallery",
    }),
    ("connect", "Get connected", {
        "title": "Get connected",
        "watch_title": "Watch", "watch_body": "Services and teaching on YouTube",
        "listen_title": "Listen", "listen_body": "Kings Portal Podcast on Spotify",
        "prayer_title": "Prayer", "prayer_body": "Send a prayer request",
        "visit_title": "Find a campus", "visit_body": "Service times and directions",
        "shuttle_title": "Need a lift?", "shuttle_body": "Ask us about the shuttle",
        "teens_title": "Teens", "teens_body": "Ask about the Teens cell group",
        "more_label": "More links", "praise_link": "Praise reports", "give_link": "Give",
        "youtube_url": "https://www.youtube.com/channel/UC_ZPT2rA26JsWdO-FnJUhQQ",
        "instagram_url": "https://www.instagram.com/kingsportal.global/",
        "spotify_url": "https://open.spotify.com/show/23jf3uGbTVxbhuBUbfiR9f",
    }),
]

OFF_HOMEPAGE = ["intro", "sermons", "events", "ministries", "praise", "locations", "giving"]
SUFFIX = " (not on homepage)"


def forwards(apps, schema_editor):
    Section = apps.get_model("core", "WebsiteSection")
    hero = Section.objects.filter(page="home", key="hero").first()
    if hero:
        content = dict(hero.content or {})
        for field, (old, new) in HERO_SEEDED.items():
            if content.get(field, old) == old:
                content[field] = new
        content.setdefault("through_line", "Come as you are.")
        hero.content = content
        hero.save(update_fields=["content"])
    for key, label, content in NEW_SECTIONS:
        Section.objects.get_or_create(page="home", key=key, defaults={"label": label, "content": content})
    for section in Section.objects.filter(page="home", key__in=OFF_HOMEPAGE):
        if not section.label.endswith(SUFFIX):
            section.label = (section.label[: 120 - len(SUFFIX)] + SUFFIX)
            section.save(update_fields=["label"])


def backwards(apps, schema_editor):
    Section = apps.get_model("core", "WebsiteSection")
    hero = Section.objects.filter(page="home", key="hero").first()
    if hero:
        content = dict(hero.content or {})
        for field, (old, new) in HERO_SEEDED.items():
            if content.get(field) == new:
                content[field] = old
        content.pop("through_line", None)
        hero.content = content
        hero.save(update_fields=["content"])
    Section.objects.filter(page="home", key__in=[key for key, _, _ in NEW_SECTIONS]).delete()
    for section in Section.objects.filter(page="home", key__in=OFF_HOMEPAGE):
        if section.label.endswith(SUFFIX):
            section.label = section.label[: -len(SUFFIX)]
            section.save(update_fields=["label"])


class Migration(migrations.Migration):
    dependencies = [("core", "0004_prefill_home_about_copy")]
    operations = [migrations.RunPython(forwards, backwards)]
