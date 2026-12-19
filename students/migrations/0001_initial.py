from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Student",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=100)),
                ("roll_number", models.CharField(max_length=30, unique=True)),
                ("email", models.EmailField(max_length=254)),
                ("department", models.CharField(choices=[("CSE","Computer Science"),("IT","Information Technology"),("ECE","Electronics"),("EEE","Electrical"),("MECH","Mechanical"),("CIVIL","Civil")], max_length=10)),
                ("year", models.PositiveSmallIntegerField(choices=[(1,"1"),(2,"2"),(3,"3"),(4,"4")])),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
            options={"ordering":["roll_number"]},
        ),
    ]
