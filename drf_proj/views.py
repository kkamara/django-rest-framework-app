from rest_framework.views import APIView
from rest_framework.response import Response
from drf_app.serializers import StudentSerializer
from drf_app.models import Student
import logging
from rest_framework.permissions import IsAuthenticated

logger = logging.getLogger(__name__)


class TestView(APIView):
    permission_classes = (IsAuthenticated,)
    
    def get(self, request, *args, **kwargs):
        query_set = Student.objects.all()
        serializer = StudentSerializer(query_set, many=True)
        return Response(serializer.data)

    def post(self, request, *args, **kwargs):
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            logger.info(f"Student created: {serializer.data}")
            return Response(serializer.data, status=201)
        logger.error(f"Student creation failed: {serializer.errors}")
        return Response(serializer.errors, status=400)


class TestViewId(APIView):
    permission_classes = (IsAuthenticated,)

    def get(self, request, student_id, *args, **kwargs):
        logger.info(f"Student ID: {student_id}")
        try:
            student = Student.objects.get(id=student_id)
        except Student.DoesNotExist:
            logger.error(f"Student with ID {student_id} not found")
            return Response({"error": "Student not found"}, status=404)
        serializer = StudentSerializer(student)
        logger.info(f"Student data: {serializer.data}")
        return Response(serializer.data)
