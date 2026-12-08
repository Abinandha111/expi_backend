from django.shortcuts import render

from rest_framework.generics import CreateAPIView
from rest_framework.views import APIView
from rest_framework import authentication,permissions
from rest_framework.response import Response

from accounts.serializers import TutorSerializer,TutorProfileSerializer,StudentSerializer,StudentProfileSerializer
from accounts.models import TutorProfile,StudentProfile
# Create your views here.

class TutorSignUpView(CreateAPIView):

    serializer_class = TutorSerializer


class TutorProfileRetrieveUpdateView(APIView):

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [permissions.IsAuthenticated]


    def get(self,request):

        auth_user = request.user

        qs = TutorProfile.objects.get(user=auth_user)

        serializer_instance = TutorProfileSerializer(qs)

        return Response(serializer_instance.data)

    def put(self,request):

        form_data = request.data

        instance = TutorProfile.objects.get(user=request.user)

        serializer_instance = TutorProfileSerializer(data=form_data,instance=instance)

        if serializer_instance.is_valid():

            serializer_instance.save()

            return Response(serializer_instance.data)

        else:

            return Response(serializer_instance.errors)

class StudentSignUpView(CreateAPIView):

    serializer_class = StudentSerializer


class StudentProfileRetrieveUpdateView(APIView):

    authentication_classes = [authentication.TokenAuthentication]
    
    permission_classes = [permissions.IsAuthenticated]

    def get(self,request):

        auth_user = request.user

        qs = StudentProfile.objects.get(user=auth_user)

        serializer_instance = StudentProfileSerializer(qs)

        return Response(serializer_instance.data)

    def put(self,request):

        form_data = request.data
        
        instance = StudentProfile.objects.get(user=request.user)

        serializer_instance = StudentProfileSerializer(data=form_data,instance=instance)

        if serializer_instance.is_valid():

            serializer_instance.save()

            return Response(serializer_instance.data)

        else:

            return Response(serializer_instance.errors)

