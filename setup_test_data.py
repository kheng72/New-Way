import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'attendance_system.settings')
django.setup()

from accounts.models import User

# Create a Teacher
if not User.objects.filter(username='teacher1').exists():
    teacher = User.objects.create_user(username='teacher1', password='password123', email='teacher1@example.com', first_name='John', last_name='Doe', role='teacher')
    print("Created teacher1 / password123")

# Create a Student
if not User.objects.filter(username='student1').exists():
    student = User.objects.create_user(username='student1', password='password123', email='student1@example.com', first_name='Jane', last_name='Smith', role='student', student_id='S12345')
    print("Created student1 / password123")
    
# Create an admin/superuser
if not User.objects.filter(username='admin').exists():
    admin = User.objects.create_superuser(username='admin', password='adminpassword', email='admin@example.com', role='teacher')
    print("Created admin / adminpassword")

print("Data setup complete.")
