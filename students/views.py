
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login, logout
from django.contrib.auth.decorators import login_required
from django.db import transaction
from .models import student
from django.shortcuts import get_object_or_404
from .models import student, Attendance


# STUDENT REGISTRATION
def register(request):

    if request.method == 'POST':

        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip().lower()
        phoneno = request.POST.get('phoneno', '').strip()
        age = request.POST.get('age', '').strip()
        course = request.POST.get('course', '').strip()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')
        address = request.POST.get('address', '').strip()

        # Validate required fields
        if not all([name, email, phoneno, age, course,
                    password, confirm_password, address]):
            return render(request, 'register.html', {
                'error': 'Please fill in all fields.'
            })

        # Check password confirmation
        if password != confirm_password:
            return render(request, 'register.html', {
                'error': 'Passwords do not match.'
            })

        # Check email already exists
        if User.objects.filter(email__iexact=email).exists():
            return render(request, 'register.html', {
                'error': 'Email already registered.'
            })

        if student.objects.filter(email__iexact=email).exists():
            return render(request, 'register.html', {
                'error': 'Student email already exists.'
            })

        # Validate age
        try:
            age = int(age)
            if age <= 0 or age > 120:
                raise ValueError
        except ValueError:
            return render(request, 'register.html', {
                'error': 'Please enter a valid age.'
            })

        # Save User and Student together
        with transaction.atomic():

            user = User.objects.create_user(
                username=email,
                first_name=name,
                email=email,
                password=password
            )

            student.objects.create(
                user=user,
                name=name,
                email=email,
                phoneno=phoneno,
                age=age,
                course=course,
                adress=address
            )

        return redirect('login')

    return render(request, 'register.html')


# STUDENT LOGIN
def login(request):

    if request.method == 'POST':

        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')

        user = authenticate(
            request,
            username=email,
            password=password
        )

        if user is not None:

            auth_login(request, user)

            return redirect('dashboard')

        return render(request, 'login.html', {
            'error': 'Invalid email or password.'
        })

    return render(request, 'login.html')


# STUDENT DASHBOARD
@login_required(login_url='login')
def dashboard(request):

    student_data = student.objects.filter(
        user=request.user
    ).first()

    if student_data is None:
        return render(request, 'complete_profile.html')

    return render(request, 'dashboard.html', {
        'student': student_data
    })



# STUDENT LOGOUT
@login_required(login_url='login')
def student_logout(request):

    if request.method == 'POST':
        logout(request)

    return redirect('login')

@login_required(login_url='login')
def profile(request):

    student_data = get_object_or_404(
        student,
        user=request.user
    )

    return render(request, 'profile.html', {
        'student': student_data
    })

@login_required(login_url='login')
def my_courses(request):

    student_data = get_object_or_404(
        student,
        user=request.user
    )

    course_name = student_data.course.strip().lower()

    course_topics = {
        'python': [
            'Python',
            'SQL',
            'HTML',
            'CSS',
            'Django',
            'JavaScript',
            'React'
        ],

        'python full stack': [
            'Python',
            'SQL',
            'HTML',
            'CSS',
            'JavaScript',
            'Django',
            'React'
        ],

        'java': [
            'Core Java',
            'OOP Concepts',
            'SQL',
            'HTML',
            'CSS',
            'JavaScript',
            'Spring Boot'
        ],

        'java full stack': [
            'Core Java',
            'Advanced Java',
            'SQL',
            'HTML',
            'CSS',
            'JavaScript',
            'Spring Boot',
            'React'
        ],

        'data science': [
            'Python',
            'NumPy',
            'Pandas',
            'Matplotlib',
            'Statistics',
            'Machine Learning',
            'Deep Learning'
        ]
    }

    topics = course_topics.get(course_name, [])

    return render(request, 'courses.html', {
        'student': student_data,
        'topics': topics
    })

@login_required(login_url='login')
def attendance(request):

    student_data = get_object_or_404(
        student,
        user=request.user
    )

    records = Attendance.objects.filter(
        student=student_data
    ).order_by('-date')

    total_days = records.count()

    present_days = records.filter(
        status='Present'
    ).count()

    absent_days = records.filter(
        status='Absent'
    ).count()

    percentage = (
        round((present_days / total_days) * 100, 2)
        if total_days > 0 else 0
    )

    context = {
        'student': student_data,
        'records': records,
        'total_days': total_days,
        'present_days': present_days,
        'absent_days': absent_days,
        'percentage': percentage,
    }

    return render(request, 'attendance.html', context)
