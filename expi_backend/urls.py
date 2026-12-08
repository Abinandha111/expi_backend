"""
URL configuration for expi_backend project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from accounts.views import TutorSignUpView,TutorProfileRetrieveUpdateView,StudentSignUpView,StudentProfileRetrieveUpdateView

from rest_framework.authtoken.views import ObtainAuthToken

from assessment_management.views import AssessmentCreateListView,AssessmentRetrieveUpdateDeleteView

from questions_management.views import QuestionCreateView,QuestionRetrieveUpdateDeleteView

from submission_management.views import SubmissionStartView,SubmissionEndView,SubmissionListView,StudentResultView

from answer_management.views import AnswerCreateView,AnswerEvaluateView

urlpatterns = [
    path('admin/', admin.site.urls),

    #account
    path('tutor/signup/',TutorSignUpView.as_view()),
    path('tutor/profile/',TutorProfileRetrieveUpdateView.as_view()),

    #student
    path('student/signup/',StudentSignUpView.as_view()),
    path('student/profile/',StudentProfileRetrieveUpdateView.as_view()),

    #token
    path('token/',ObtainAuthToken.as_view()),


    #assessment
    path('assessments/',AssessmentCreateListView.as_view()),
    path('assessments/<int:pk>/',AssessmentRetrieveUpdateDeleteView.as_view()),

    #questions
    path('assessment/<int:pk>/questions/',QuestionCreateView.as_view()),
    path('question/<int:pk>/',QuestionRetrieveUpdateDeleteView.as_view()),

     #submisstions
    path('assessment/<int:pk>/submission/',SubmissionStartView.as_view()),
    path('submission/<int:pk>/submit/',SubmissionEndView.as_view()),
    path('assessment/<int:pk>/submissions',SubmissionListView.as_view()),
    path('submission/<int:pk>/result/',StudentResultView.as_view()),

    #answer
    path("submission/<int:sub_id>/question/<int:q_id>/answer/", AnswerCreateView.as_view()),
    path("answer/<int:pk>/evaluate/",AnswerEvaluateView.as_view()),

    
]
