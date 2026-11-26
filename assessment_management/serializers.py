

from rest_framework import serializers

from assessment_management.models import Assessment
from questions_management.models import Question
from questions_management.serializers import QuestionSerializer

from datetime import datetime

class AssessmentSerializer(serializers.ModelSerializer):

    questions_count = serializers.SerializerMethodField(read_only=True)
    questions = serializers.SerializerMethodField(read_only=True)

    class Meta:

        model = Assessment

        fields = "__all__"

        read_only_fields = ["id","tutor","slug","created_at","updated_at"]


    def validate_exam_date(self, value):

        today = datetime.now().date()

        if value < today:
            raise serializers.ValidationError("Invalid date")

        return value

    def get_questions_count(self,obj):
    
            return Question.objects.filter(assessment=obj).count()
    
    def get_questions(self,obj):
    
        qs = Question.objects.filter(assessment=obj)

        serializer_instance = QuestionSerializer(qs,many=True)

        return serializer_instance.data



