from django.contrib.auth.decorators import user_passes_test
from django.contrib import messages
from django.db.models import Q, Count
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods
from .forms import StudentForm
from .models import Student

staff_required = user_passes_test(lambda u: u.is_authenticated and u.is_staff)

@staff_required
def student_list(request):
    all_students = Student.objects.all()
    query = request.GET.get("q", "").strip()
    department = request.GET.get("department", "")
    students = all_students
    if query:
        students = students.filter(Q(name__icontains=query) | Q(roll_number__icontains=query) | Q(email__icontains=query))
    if department in dict(Student.DEPARTMENTS):
        students = students.filter(department=department)
    return render(request, "students/list.html", {
        "students": students, "query": query, "department": department,
        "departments": Student.DEPARTMENTS, "total": all_students.count(),
        "department_counts": all_students.values("department").annotate(total=Count("id")).order_by("department"),
    })

@staff_required
@require_http_methods(["GET", "POST"])
def student_create(request):
    form = StudentForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Student added successfully.")
        return redirect("student_list")
    return render(request, "students/form.html", {"form": form, "title": "Add student"})

@staff_required
@require_http_methods(["GET", "POST"])
def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST if request.method == "POST" else None, instance=student)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Student updated successfully.")
        return redirect("student_list")
    return render(request, "students/form.html", {"form": form, "title": "Edit student"})

@staff_required
@require_http_methods(["GET", "POST"])
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        student.delete()
        messages.success(request, "Student deleted.")
        return redirect("student_list")
    return render(request, "students/delete.html", {"student": student})
