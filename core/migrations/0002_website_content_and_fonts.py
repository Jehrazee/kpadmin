from django.db import migrations, models


def seed_sections(apps, schema_editor):
    Section = apps.get_model("core", "WebsiteSection")
    home = [
        ("hero", "Hero", {"title": "Come as you are. Leave on fire.", "subtitle": "KP Global is a church family that loves God, loves people, and makes room for everyone. Join us this Sunday, in person or online."}),
        ("times", "Service times", {"sunday_day": "Sun", "sunday_title": "Worship Service", "sunday_body": "10am (HQ, Luton, Coventry, London, Abuja) · Northampton 4pm", "tuesday_day": "Tue", "tuesday_title": "Bible Study", "tuesday_body": "7:00 PM · Luton in person", "thursday_day": "Thurs", "thursday_title": "Bible Study", "thursday_body": "7:00 PM · HQ and other campuses online", "friday_day": "Fri", "friday_title": "Cell", "friday_body": "6:30–7:30 PM · Across various campuses and postcodes"}),
        ("intro", "Our church family", {"title": "We are a church family in the city.", "body": "We worship together, learn from the Bible together, and carry each other’s burdens. Whoever you are and wherever you are in life, there is a place for you here.", "gather_title": "Gather", "gather_body": "Worship, prayer and teaching every week.", "grow_title": "Grow", "grow_body": "Small groups and ministries to help you grow in faith.", "go_title": "Go", "go_body": "Serve the city and share the good news."}),
        ("sermons", "Latest messages", {"title": "Latest messages", "subtitle": "Watch or listen to recent teaching from Pastor Ade and guest speakers."}),
        ("events", "What’s coming up", {"title": "What’s coming up", "subtitle": "Services, study, fellowship and special occasions. Everyone is welcome."}),
        ("devotional", "Today’s devotional", {}), ("wisdom", "Wisdom Nugget", {"title": "Wisdom Nugget", "body": "Society is not to teach you the way of life, the word of God is to teach you the way of life."}),
        ("ministries", "Find your place to serve", {"title": "Find your place to serve", "subtitle": "Every ministry is a way to belong. Pick one and say hello."}),
        ("praise", "Praise reports", {"title": "God is still answering prayers", "subtitle": "Praise reports shared by our church family."}),
        ("locations", "Locations", {"title": "Find a KP Global near you"}),
        ("giving", "Giving", {"title": "Give towards what God is doing", "subtitle": "Your generosity funds ministry, outreach and care for people in our community. Every gift counts."}),
    ]
    about = [
        ("hero", "About introduction", {"title": "About KP Global", "subtitle": "A church family that loves God, loves people and makes room for everyone."}),
        ("story", "Our story", {"title": "We exist to help people know God and make Him known.", "body": "That means worship that is honest, teaching that is rooted in the Bible, and a community where nobody walks alone.", "history": "KP Global began as a small gathering and has grown into a church family across several campuses and online. Our name and our flame remind us of the same thing: a faith that is alive, warm and meant to be shared.", "community": "On any Sunday you will find families, students, singles and seniors worshipping side by side. We are not perfect people, we are people who have found grace and want to pass it on."}),
        ("stats", "Church stats", {"service_count": "3", "service_label": "services every week", "ministry_count": "6", "ministry_label": "ministries to join", "campus_count": "6", "campus_label": "campuses", "online_count": "1", "online_label": "online church"}), ("beliefs", "What we believe", {"title": "What we believe", "subtitle": "We believe in the message of grace.", "bible_title": "The Bible", "bible_body": "We believe the Bible is God’s inspired Word, and the final authority for what we believe and how we live.", "god_title": "God", "god_body": "We believe in one God, eternally existing as Father, Son and Holy Spirit.", "jesus_title": "Jesus Christ", "jesus_body": "We believe Jesus is the Son of God, who died for our sins, rose again, and will return.", "salvation_title": "Salvation", "salvation_body": "We believe salvation is God’s gift, received by grace through faith in Jesus Christ alone.", "spirit_title": "The Holy Spirit", "spirit_body": "The Holy Spirit dwells in every believer who has proclaimed Jesus as their Lord and Saviour.", "church_title": "The Church", "church_body": "We believe the church is the body of Christ, called to worship, grow together and share the gospel."}),
        ("leaders", "Meet our leaders", {"title": "Meet our leaders", "subtitle": "Pastors and ministry leaders who serve this church family."}),
        ("visit", "Visit invitation", {"title": "We would love to meet you", "subtitle": "Plan a visit and we will save you a seat."}),
    ]
    for page, rows in (("home", home), ("about", about)):
        for key, label, content in rows:
            Section.objects.get_or_create(page=page, key=key, defaults={"label": label, "content": content})


class Migration(migrations.Migration):
    dependencies = [("core", "0001_initial")]
    operations = [
        migrations.CreateModel(name="FontSettings", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("font_family", models.CharField(choices=[("Bricolage Grotesque", "Bricolage Grotesque"), ("Instrument Sans", "Instrument Sans"), ("EB Garamond", "EB Garamond")], default="Instrument Sans", max_length=100)),
            ("google_font_url", models.URLField(blank=True, default="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&display=swap", max_length=500)),
            ("updated_at", models.DateTimeField(auto_now=True)),
        ], options={"verbose_name_plural": "website font settings"}),
        migrations.CreateModel(name="WebsiteSection", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("page", models.CharField(choices=[("home", "Home"), ("about", "About")], max_length=12)),
            ("key", models.SlugField(max_length=60)), ("label", models.CharField(max_length=120)),
            ("is_visible", models.BooleanField(default=True)), ("content", models.JSONField(blank=True, default=dict, help_text="Text fields keyed by name. Values are plain text.")),
            ("updated_at", models.DateTimeField(auto_now=True)),
        ], options={"ordering": ("page", "id")}),
        migrations.AddConstraint(model_name="websitesection", constraint=models.UniqueConstraint(fields=("page", "key"), name="unique_website_section_page_key")),
        migrations.RunPython(seed_sections, migrations.RunPython.noop),
    ]
