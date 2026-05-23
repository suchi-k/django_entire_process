from rest_framework import serializers
from .models import School
class SchoolSerializer(serializers.Serializer):
    School_Name = serializers.CharField(max_length=100)
    age =serializers.IntegerField()
    Date_birth = serializers.IntegerField()




class SchoolSerializer(serializers.ModelSerializer):
    class Meta:
        model = School
        fields = "__all__"