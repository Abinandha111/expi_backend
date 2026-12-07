
from rest_framework.generics import CreateAPIView
from rest_framework import authentication, permissions, serializers

from answer_management.models import Answer
from answer_management.serializers import AnswerSerializer


class AnswerCreateView(CreateAPIView):

    authentication_classes = [
        authentication.TokenAuthentication
    ]

    permission_classes = [
        permissions.IsAuthenticated
    ]

    serializer_class = AnswerSerializer

    def perform_create(self, serializer):

        submission = serializer.validated_data["submission"]
        question = serializer.validated_data["question"]

        # Check submission belongs to logged-in student
        if submission.student != self.request.user:
            raise serializers.ValidationError(
                "You cannot answer another student's submission."
            )

        # Check submission is still active
        if submission.status != "started":
            raise serializers.ValidationError(
                "You cannot answer a completed submission."
            )

        # Check question belongs to the assessment
        if question.assessment != submission.assessment:
            raise serializers.ValidationError(
                "This question does not belong to this assessment."
            )

        serializer.save()