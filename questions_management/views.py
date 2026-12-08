from django.shortcuts import render,get_object_or_404

# Create your views here.
from rest_framework.generics import CreateAPIView,RetrieveAPIView,UpdateAPIView,DestroyAPIView
from rest_framework import authentication,permissions

from assessment_management.models import Assessment

from questions_management.serializers import QuestionSerializer
from questions_management.models import Question
from accounts.permissions import IsOwner,IsTutor
class QuestionCreateView(CreateAPIView):
    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [IsTutor]
    
    serializer_class = QuestionSerializer
    
    def perform_create(self, serializer):
        assessment_id = self.kwargs.get("pk")
        assessment_object = get_object_or_404(Assessment,id=assessment_id)
        return serializer.save(assessment = assessment_object)
    
class QuestionRetrieveUpdateDeleteView(RetrieveAPIView,UpdateAPIView,DestroyAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes = [IsTutor]
    
    serializer_class = QuestionSerializer
    
    queryset=Question.objects.all()
    