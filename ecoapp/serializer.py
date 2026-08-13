from rest_framework import serializers
from .models import Usermodel


class user_serial(serializers.ModelSerializer):
    class Meta:
        model=Usermodel
        fields='__all__'