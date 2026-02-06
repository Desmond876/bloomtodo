from rest_framework.views import APIView
from rest_framework import status,serializers
from rest_framework.response import Response

from . serializers import TodoSerializer
from . models import Todo

# post, get, put, patch, delete

# Create
class CreateTodoView(APIView):
#post a task ::: creating
    def post(self,request):
        try:
            serializer = TodoSerializer(data = request.data)
            if serializer.is_valid():
                serializer.save()
                return Response({"Message": "Task added successfully"}, status=status.HTTP_201_CREATED)
            else:
                return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({"Error":str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)