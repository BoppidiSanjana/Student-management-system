from django.db import models

class Student(models.Model):
    DEPARTMENTS = [
        ("CSE", "Computer Science"), ("IT", "Information Technology"),
        ("ECE", "Electronics"), ("EEE", "Electrical"),
        ("MECH", "Mechanical"), ("CIVIL", "Civil"),
    ]
    name = models.CharField(max_length=100)
    roll_number = models.CharField(max_length=30, unique=True)
    email = models.EmailField()
    department = models.CharField(max_length=10, choices=DEPARTMENTS)
    year = models.PositiveSmallIntegerField(choices=[(i, str(i)) for i in range(1, 5)])
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["roll_number"]

    def __str__(self):
        return f"{self.roll_number} - {self.name}"
