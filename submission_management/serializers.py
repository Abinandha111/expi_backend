from rest_framework import serializers

from submission_management.models import Submission


class SubmissionSerializer(serializers.ModelSerializer):
    
    class Meta:
        
        model = Submission
        
        fields = "__all__"
        
        read_only_fields = ["id","assessment","student","status","created_at","submitted_at"]