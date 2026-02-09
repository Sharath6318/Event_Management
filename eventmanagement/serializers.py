from rest_framework import serializers

from django.contrib.auth.models import User

from eventmanagement.models import Event_Db

class UserSerializer(serializers.ModelSerializer):

    class Meta:

        model = User

        fields = ['id', 'username', 'email', 'password']

        read_only_fields = ['id']


    def create(self, validated_data):
        return User.objects.create_user(**validated_data)
    
class EventSerialiszer(serializers.ModelSerializer):

    class Meta:

        model = Event_Db

        fields = "__all__"

        read_only_fields = ['id', 'owner', 'created_at', 'updated_at']

