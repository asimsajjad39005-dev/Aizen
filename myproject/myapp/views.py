from django.shortcuts import render
from .models import StudentDetails
from .serializers import StudentDetailsSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
# Create your views here.

class StudentDetailsView(APIView):
    def get (self, request):
        students = StudentDetails.objects.all()
        serializer= StudentDetailsSerializer(students, many=True)
        return Response(serializer.data)
    
    def post (self,request):
        serializer=StudentDetailsSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)
        
