from django.urls import path
from .views import StudentDetailsView

urlpatterns = [
    path('students/',StudentDetailsView.as_view(), name='student-list'),
]