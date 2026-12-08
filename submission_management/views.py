from django.shortcuts import render,get_object_or_404


from rest_framework.generics import CreateAPIView,ListAPIView,UpdateAPIView,RetrieveAPIView,DestroyAPIView

from rest_framework import authentication,permissions,serializers

from submission_management.serializers import SubmissionSerializer
from submission_management.models import Submission

from assessment_management.models import Assessment

from accounts.permissions import IsSubmissionOwner,IsTutor

from datetime import datetime

from submission_management.serializers import SubmissionResultSerializer
# Create your views here.


class SubmissionStartView(CreateAPIView):
    authentication_classes = [authentication.TokenAuthentication]
    
    permission_classes = [permissions.IsAuthenticated]
    
    serializer_class = SubmissionSerializer
    
    def perform_create(self, serializer):
        
        assessment_id = self.kwargs.get("pk")
        
        assessment_object = get_object_or_404(Assessment,id=assessment_id)

        if Submission.objects.filter(
            assessment=assessment_object,
            student=self.request.user
        ).exists():

            raise serializers.ValidationError(
                "You have already submitted this assessment."
            )
        
        serializer.save(assessment=assessment_object,student=self.request.user)
        
class SubmissionEndView(UpdateAPIView):
    authentication_classes = [authentication.TokenAuthentication]
    
    permission_classes = [IsSubmissionOwner]
    
    serializer_class = SubmissionSerializer
    
    def get_queryset(self):
        return Submission.objects.filter(student=self.request.user)
    
    
    def perform_update(self, serializer):
        serializer.save(status="Completed",submitted_at=datetime.now())
        
        
    
class SubmissionListView(ListAPIView):
    
    authentication_classes = [authentication.TokenAuthentication]
        
    permission_classes = [IsTutor]
    
    serializer_class = SubmissionSerializer
    
    def get_queryset(self):
        return Submission.objects.filter(assessment=self.kwargs.get("pk"),assessment__tutor=self.request.user)


class StudentResultView(RetrieveAPIView):

    authentication_classes = [
        authentication.TokenAuthentication
    ]

    permission_classes = [
        permissions.IsAuthenticated
    ]

    serializer_class = SubmissionResultSerializer

    def get_queryset(self):
        return Submission.objects.filter(
            student=self.request.user,
            status="Completed"
        )