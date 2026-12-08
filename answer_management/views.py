
from rest_framework.generics import CreateAPIView,UpdateAPIView,RetrieveAPIView
from rest_framework import authentication, permissions, serializers

from answer_management.models import Answer
from answer_management.serializers import AnswerSerializer

from submission_management.models import Submission
from questions_management.models import Question

from answer_management.serializers import EvaluateSerailzer

from django.shortcuts import get_object_or_404

from accounts.permissions import IsTutor
class AnswerCreateView(CreateAPIView):

    authentication_classes = [
        authentication.TokenAuthentication
    ]

    permission_classes = [
        permissions.IsAuthenticated
    ]

    serializer_class = AnswerSerializer

    def perform_create(self, serializer):

        

        submission_id = self.kwargs.get("sub_id")

        submission_object = get_object_or_404(Submission,id=submission_id)

        if submission_object.student != self.request.user:

            raise serializers.ValidationError(
                "you don't have acccess to use this submission"
            )
        question_id = self.kwargs.get("q_id")

        question_object = get_object_or_404(Question,id=question_id)

        if question_object.assessment != submission_object.assessment:

            raise serializers.ValidationError(
                "this question does not belong to this assessment"
            )

        if submission_object.status != "started":

            raise serializers.ValidationError(
                "submission is already completed"
            )

        if Answer.objects.filter(
            submission=submission_object,
            question=question_object
        ).exists():

            raise serializers.ValidationError(
                "Answer already submitted for this question"
            )

        serializer.save(submission=submission_object,question=question_object)


class AnswerEvaluateView(RetrieveAPIView,UpdateAPIView):
    
    authentication_classes = [
        authentication.TokenAuthentication
    ]

    permission_classes = [
        IsTutor
    ]
    
    serializer_class = EvaluateSerailzer
    
    def get_queryset(self):
        return Answer.objects.filter(submission__assessment__tutor = self.request.user)