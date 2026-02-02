from rest_framework import serializers
from .models import School, SchoolFeature, SchoolImage


class SchoolFeatureSerializer(serializers.ModelSerializer):
    class Meta:
        model = SchoolFeature
        fields = ("id", "title", "description")


class SchoolImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = SchoolImage
        fields = ("id", "image")


class SchoolSerializer(serializers.ModelSerializer):
    features = SchoolFeatureSerializer(many=True, read_only=True)
    images = SchoolImageSerializer(many=True, read_only=True)

    class Meta:
        model = School
        fields = (
            "id",
            "title",
            "description",
            "features",
            "images",
        )
