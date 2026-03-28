from rest_framework.generics import ListAPIView, CreateAPIView, RetrieveUpdateDestroyAPIView
from .models import Projects
from .serializers import ProjectsSerializer

class ProjectsListAPIView(ListAPIView):
    queryset = Projects.objects.all()
    serializer_class = ProjectsSerializer



class ProjectsCreateAPIView(CreateAPIView):
    queryset = Projects.objects.all()
    serializer_class = ProjectsSerializer


class ProjectDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Projects.objects.all()
    serializer_class = ProjectsSerializer
