from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL

class Faculty(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.user.username


class Feedback(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name="student_feedback")
    faculty = models.ForeignKey(Faculty, on_delete=models.CASCADE)
    
    text = models.TextField()
    predicted_emotion = models.CharField(max_length=20)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.text

