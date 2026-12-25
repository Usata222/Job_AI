from django.urls import path

from .views import ProfileView, ResumeAnalyzeView, ResumeView

urlpatterns = [
    path('', ProfileView.as_view(), name='profile'),
    path('resume/', ResumeView.as_view(), name='resume'),
    path('resume/analyze/', ResumeAnalyzeView.as_view(), name='resume_analyze'),
]