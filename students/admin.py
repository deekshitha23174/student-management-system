from django.contrib import admin

# Register your models here.

from django.contrib import admin
from .models import student, Attendance


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):

    list_display = (
        'attendance_id',
        'student',
        'date',
        'status'
    )

    list_filter = ('date', 'status')

    search_fields = (
        'student__name',
        'student__email'
    )


# Keep your existing StudentAdmin and CourseAdmin
