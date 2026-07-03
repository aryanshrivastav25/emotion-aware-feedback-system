from django.urls import path
from feedback import views

urlpatterns = [
    path('give-feedback/', views.give_feedback, name='give_feedback'),
    path('faculty-dashboard/', views.faculty_dashboard, name='faculty_dashboard'),
    path('student-dashboard/', views.student_dashboard, name='student_dashboard'),
]