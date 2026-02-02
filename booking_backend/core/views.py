from rest_framework.generics import RetrieveAPIView
from .models import School
from .serializers import SchoolSerializer


class SchoolView(RetrieveAPIView):
    serializer_class = SchoolSerializer

    def get_object(self):
        return School.objects.first()

