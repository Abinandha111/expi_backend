

from rest_framework import serializers

from assessment_management.models import Assessment

from datetime import datetime

class AssessmentSerializer(serializers.ModelSerializer):

    class Meta:

        model = Assessment

        fields = "__all__"

        read_only_fields = ["id","tutor","slug","created_at","updated_at"]


    def validate_exam_date(self, value):

        today = datetime.now().date()

        if value < today:
            raise serializers.ValidationError("Invalid date")

        return value

