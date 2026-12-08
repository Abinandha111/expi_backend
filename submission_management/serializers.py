from rest_framework import serializers

from submission_management.models import Submission

from django.db.models import Sum

class SubmissionSerializer(serializers.ModelSerializer):

    
    class Meta:
        
        model = Submission
        
        fields = "__all__"
        
        read_only_fields = ["id","assessment","student","status","created_at","submitted_at"]


class SubmissionResultSerializer(serializers.ModelSerializer):

    total_mark = serializers.SerializerMethodField()

    class Meta:
        model = Submission
        fields = [
            'id',
            'assessment',
            'status',
            'submitted_at',
            'total_mark'
        ]

    def get_total_mark(self, obj):
        result = obj.answers.aggregate(
        total=Sum('mark')
        )
        return result['total'] or 0