
from rest_framework import serializers

from answer_management.models import Answer


class AnswerSerializer(serializers.ModelSerializer):

    class Meta:
        model = Answer

        fields = "__all__"

        read_only_fields = [
            "id",
            "mark",
            "remark",
            "created_at",
            "updated_at",
            "submission",
            "question"
        ]

class EvaluateSerailzer(serializers.ModelSerializer):

   class Meta:

        model = Answer
       
        fields = "__all__"
    
        read_only_fields = [
                    "id",
                    "answer_text",
                    "created_at",
                    "updated_at",
                    "submission",
                    "question"
                ]