from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["name", "roll_number", "email", "department", "year"]

    def clean_roll_number(self):
        return self.cleaned_data["roll_number"].strip().upper()
