from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from .models import Student

class StudentTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user("staff", password="test-pass-123", is_staff=True)
        self.data = {"name":"Demo Student","roll_number":"CSE001","email":"demo@example.com","department":"CSE","year":2}

    def test_guest_redirected(self):
        self.assertEqual(self.client.get(reverse("student_list")).status_code, 302)

    def test_nonstaff_redirected(self):
        user = get_user_model().objects.create_user("ordinary", password="test-pass-123")
        self.client.force_login(user)
        self.assertEqual(self.client.get(reverse("student_list")).status_code, 302)

    def test_crud_search_and_duplicate_validation(self):
        self.client.force_login(self.user)
        self.assertRedirects(self.client.post(reverse("student_create"), self.data), reverse("student_list"))
        student = Student.objects.get(roll_number="CSE001")
        self.assertContains(self.client.get(reverse("student_list"), {"q":"Demo"}), "Demo Student")
        self.assertNotContains(self.client.get(reverse("student_list"), {"q":"missing"}), "Demo Student")
        self.assertEqual(self.client.post(reverse("student_create"), self.data).status_code, 200)
        self.assertEqual(Student.objects.count(), 1)
        self.data["name"] = "Updated Student"
        self.client.post(reverse("student_update", args=[student.pk]), self.data)
        student.refresh_from_db()
        self.assertEqual(student.name, "Updated Student")
        self.client.get(reverse("student_delete", args=[student.pk]))
        self.assertTrue(Student.objects.filter(pk=student.pk).exists())
        self.client.post(reverse("student_delete", args=[student.pk]))
        self.assertFalse(Student.objects.filter(pk=student.pk).exists())
