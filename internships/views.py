
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import InternshipRequest
from .serializers import InternshipRequestSerializer


# GET all requests and POST a new request
class InternshipRequestListCreateView(generics.ListCreateAPIView):

    queryset = InternshipRequest.objects.all()
    serializer_class = InternshipRequestSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        queryset = InternshipRequest.objects.all()

        status_value = self.request.query_params.get('status')

        if status_value:
            queryset = queryset.filter(
                status=status_value.upper()
            )

        return queryset

    def perform_create(self, serializer):
        serializer.save(student=self.request.user)


# GET one, PUT, PATCH and DELETE
class InternshipRequestDetailView(generics.RetrieveUpdateDestroyAPIView):

    queryset = InternshipRequest.objects.all()
    serializer_class = InternshipRequestSerializer
    permission_classes = [IsAuthenticated]
