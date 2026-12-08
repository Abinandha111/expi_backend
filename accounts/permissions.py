from rest_framework.permissions import BasePermission

class IsOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.tutor == request.user 
    


class IsTutor(BasePermission):

    def has_permission(self, request, view):
         return (
            request.user.is_authenticated
            and request.user.role == "tutor"
        )


class IsSubmissionOwner(BasePermission):

    def has_object_permission(self, request, view, obj):
        return obj.student == request.user