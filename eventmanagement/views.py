from django.shortcuts import render

from rest_framework.generics import CreateAPIView, ListAPIView, RetrieveAPIView, UpdateAPIView, DestroyAPIView
from rest_framework.response import Response
from rest_framework import authentication, permissions

from eventmanagement.serializers import UserSerializer, EventSerialiszer
from eventmanagement.permissions import IsOwner
from eventmanagement.models import Event_Db

class RegisterView(CreateAPIView):

    serializer_class = UserSerializer


class EventListCreateView(CreateAPIView, ListAPIView):

    serializer_class = EventSerialiszer

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [IsOwner]

    def perform_create(self, serializer):
        return serializer.save(owner = self.request.user)
    
    def get_queryset(self):

        return Event_Db.objects.filter(owner = self.request.user)
    

class EventRetriveUpdateDeleteView(RetrieveAPIView, UpdateAPIView, DestroyAPIView):

    serializer_class = EventSerialiszer

    queryset = Event_Db.objects.all()
    


    





