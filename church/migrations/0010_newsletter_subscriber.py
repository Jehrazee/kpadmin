from django.db import migrations, models
import django.utils.timezone


def copy_existing_subscribers(apps, schema_editor):
    ContactMessage = apps.get_model("church", "ContactMessage")
    NewsletterSubscriber = apps.get_model("church", "NewsletterSubscriber")
    database = schema_editor.connection.alias

    legacy_subscribers = (
        ContactMessage.objects.using(database)
        .filter(kind="subscribe")
        .order_by("created_at", "pk")
        .values_list("email", "created_at")
    )
    for email, created_at in legacy_subscribers.iterator():
        normalized_email = (email or "").strip().lower()
        if normalized_email:
            NewsletterSubscriber.objects.using(database).get_or_create(
                email=normalized_email,
                defaults={"subscribed_at": created_at},
            )


class Migration(migrations.Migration):
    dependencies = [
        ("church", "0009_gallery_image"),
    ]

    operations = [
        migrations.CreateModel(
            name="NewsletterSubscriber",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("email", models.EmailField(max_length=254, unique=True)),
                ("subscribed_at", models.DateTimeField(db_index=True, default=django.utils.timezone.now)),
            ],
            options={
                "ordering": ("-subscribed_at", "-pk"),
            },
        ),
        migrations.RunPython(copy_existing_subscribers, migrations.RunPython.noop),
    ]
