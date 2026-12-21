
from django.db import models
from django.contrib.auth.models import User


class student(models.Model):

    student_id = models.AutoField(primary_key=True)

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    name = models.CharField(max_length=100)

    email = models.EmailField(unique=True)

    phoneno = models.CharField(max_length=15)

    age = models.IntegerField()

    gender = models.CharField(
        max_length=6,
        blank=True,
        default=""
    )

    course = models.CharField(
        max_length=100,
        blank=True,
        default=""
    )

    adress = models.TextField()

    dob = models.DateField(
        null=True,
        blank=True
    )

    admssion_date = models.DateField(
        auto_now_add=True
    )

    def __str__(self):
        return self.name
    


class Attendance(models.Model):

    STATUS_CHOICES = [
        ('Present', 'Present'),
        ('Absent', 'Absent'),
    ]

    attendance_id = models.AutoField(primary_key=True)

    student = models.ForeignKey(
        student,
        on_delete=models.CASCADE,
        related_name='attendance_records'
    )

    date = models.DateField()

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES
    )

    def __str__(self):
        return f"{self.student.name} - {self.date} - {self.status}"

    class Meta:
        ordering = ['-date']
        constraints = [
            models.UniqueConstraint(
                fields=['student', 'date'],
                name='unique_student_attendance_per_day'
            )
        ]
