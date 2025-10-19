from .models import * 
from rest_framework.serializers import ModelSerializer
from rest_framework import serializers
from users.serializers import UserSerializer


class CourseDisplaySerializer(ModelSerializer):
    student_no = serializers.IntegerField(source= 'get_enrolled_students')
    class Meta:
        model = Course
        fields = [
            "'course_uuid",
            "title",
            'student_no',
            'author',
            'image_url',
            'price'
        ]

class CommentSerilaizer(ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = Comment
        exclude = [
            'id'
        ]

class EpisodeUnPaidSerializer(ModelSerializer):
    length=serializers.CharField(source='get_video_length_time')
    class Meta:
        model=Episode
        exclude=[
            "file",
        ]

class EpisodePaidSerializer(ModelSerializer):
    length=serializers.CharField(source='get_video_length_time')
    file=serializers.CharField(source='get_absolute_url')
    class Meta:
        model=Episode
        fields=[
            "title",
            "file",
            "length",
        ]

class CourseSectionUnPaidSerializer(ModelSerializer):
    episodes=EpisodePaidSerializer(many=True)
    total_duration=serializers.CharField(source='total_length')
    class Meta:
        model=CourseSection
        fields=[
            "section_title",
            "section_number",
            "episodes",
            "total_duration"
        ]

class CourseSectionPaidSerializer(ModelSerializer):
    episodes=EpisodePaidSerializer(many=True)
    total_duration=serializers.CharField(source='total_length')
    class Meta:
        model=CourseSection
        fields=[
            "section_title",
            "section_number",
            "episodes",
            "total_duration"
        ]

class CourseUnPaidSerializer(ModelSerializer):
    comments = CommentSerilaizer(many=True)
    author = UserSerializer()
    course_section = CourseSectionUnPaidSerializer(many=True) 
    student_no = serializers.IntegerField(source='get_enrolled_student')
    total_lectures = serializers.IntegerField(source='get_total_lectures')
    tota_duration = serializers.CharField(source="total_course_length")
    class Meta:
        model = Course
        exclude = [
            'id'
        ]

class CourseListSerializer(ModelSerializer):

    # rating=serializers.IntegerField(source='get_rating')
    student_no=serializers.IntegerField(source='get_enrolled_students')
    author=UserSerializer()
    description=serializers.CharField(source='get_brief_description')
    total_lectures=serializers.IntegerField(source="get_total_lectures")
    class Meta:
        model=Course
        fields=['course_uuid',"title",'student_no',"author","price","image_url",'description','total_lectures']

class CartItemSerializer(ModelSerializer):

    author = UserSerializer()
    image_url = serializers.CharField(source='get_image_absolute_url')


    class Meta:
        model = Course
        fields = [
            'author',
            'title',
            'price',
            "image_url",
            ]

class CoursePaidSerializer(ModelSerializer):
    comments = CommentSerilaizer(many=True)
    author = UserSerializer()
    course_section = CourseSectionPaidSerializer(many=True) 
    student_no = serializers.IntegerField(source='get_enrolled_student')
    total_lectures = serializers.IntegerField(source='get_total_lectures')
    tota_duration = serializers.CharField(source="total_course_length")
    class Meta:
        model = Course
        exclude = [
            'id'
        ]