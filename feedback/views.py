from django.shortcuts import render, redirect
from .forms import FeedbackForm
from .models import Feedback, Faculty
from .ml_model import predict_single
from django.contrib.auth.decorators import login_required
from collections import Counter
import json

@login_required
def give_feedback(request):

    if request.user.role != "student":
        return redirect('faculty_dashboard')

    if request.method == "POST":
        form = FeedbackForm(request.POST)

        if form.is_valid():
            feedback = form.save(commit=False)

            feedback.student = request.user

            selected_faculty = form.cleaned_data['faculty']
            feedback.faculty = selected_faculty
            emotion = predict_single(feedback.text)
            feedback.predicted_emotion = emotion

            feedback.save()

            return redirect('student_dashboard')

    else:
        form = FeedbackForm()

    return render(request, 'feedback/give_feedback.html', {'form': form})



@login_required
def student_dashboard(request):
    feedbacks = Feedback.objects.select_related('faculty__user').filter(student=request.user)

    return render(request, 'feedback/student_dashboard.html', {
        'feedbacks': feedbacks
    })


@login_required
def faculty_dashboard(request):
    faculty = Faculty.objects.get(user=request.user)
    feedbacks = Feedback.objects.select_related('student', 'faculty__user').filter(faculty=faculty)

    emotions = [f.predicted_emotion for f in feedbacks]
    summary = dict(Counter(emotions))
    context = {
        "summary_json": json.dumps(summary),
        "feedbacks": feedbacks
    }
    return render(request, 'feedback/faculty_dashboard.html', context)