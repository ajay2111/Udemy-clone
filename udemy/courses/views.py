from django.shortcuts import render
from rest_framework.views import APIView
from courses.models import *
from rest_framework.response import Response
from rest_framework import status 
from .serializers import *
from django.http import HttpResponseBadRequest

from .serializers import CourseDisplaySerializer, CourseUnPaidSerializer, CourseListSerializer, CoursePaidSerializer
from django.db.models import Q
import json


class CoursesHomeView(APIView):
    def get(self,request,*args, **kwargs):
        sectors=Sector.objects.order_by('?')[:6]

        sector_response=[]

        for sector in sectors:
            sector_courses=sector.related_courses.order_by('?')[:4]
            courses_serializer=CourseDisplaySerializer(sector_courses,many=True)
            sector_obj={
                "sector_name": sector.name,
                "sector_uuid": sector.sector_uuid,
                "featured_courses": courses_serializer.data,
                "sector_image":sector.sector_image.url
            }
            sector_response.append(sector_obj)

        # serializer=SectorSerializer(sectors=sector_response,many=True)
        
        return Response(data=sector_response,status=status.HTTP_200_OK)

class CourseDetailPage(APIView):
    
    def get(self, request, course_uuid, *args, **kwargs):
        course = Course.objects.filter(course_uuid=course_uuid)
        if not course:
            raise HttpResponseBadRequest("course does not exist")
        
        serilaizer = CourseUnPaidSerializer(course[0])
        return Response(serilaizer.data, status=status.HTTP_200_OK)
    
class CourseSearch(APIView):
    def get(self,request,sector_uuid,*args, **kwargs):
        sector=Sector.objects.filter(sector_uuid=sector_uuid)

        if not sector:
            return HttpResponseBadRequest("Course sector does not exist")

        sector_courses=sector[0].related_courses.all()

        serializer=CourseListSerializer(sector_courses,many=True)

        total_students=0

        for course in sector_courses:
            total_students+=course.get_enrolled_students()

        return Response({'data':serializer.data,
                        'sector_name':sector[0].name,
                        'total_students':total_students,
                        'image':sector[0].sector_image.url},
                        status=status.HTTP_200_OK)


class SearchCourse(APIView):

    def get(self,request,search_term):
        matches= Course.objects.filter(Q(title__icontains=search_term)|
            Q(description__icontains=search_term))

        serializer=CourseListSerializer(matches,many=True)

        return Response(data=serializer.data)
    
class AddComment(APIView):
    
    def get(self, request, course_uuid, *args, **kwargs):

        try:
            Course.object.get(course_uuid=course_uuid)
        except Course.DoesNotExist:
            return Response(status=status.HTTP_400_BAD_REQUEST) 

        content = json.loads(request.body)

        if not content.get('messge'):
            return Response(status=status.HTTP_400_BAD_REQUEST)
        
        serializer = CommentSerilaizer(data=content)

        if serializer.is_valid():
            comment = serializer.save(user=request.user)

            Course.comment.add(comment)

            return Response(status=status.HTTP_200_OK)

        else:
            return Response(data=serializer.errors,status=status.HTTP_400_BAD_REQUEST)

class GetCartDeatilView(APIView):

    def post(self, request):
        try:
            body = json.loads(request.body)
        except json.decoder.JSONDecodeError:
            return HttpResponseBadRequest()
        
        if type(body.get('cart')) != list:
            return HttpResponseBadRequest
        
        if len(body.get('cart')) == 0 :
            return request([])
        
        courses = []
        for uuid in request.get('cart'):
            item = Course.objects.filter(course_uuid=uuid)

            if not item:
                return HttpResponseBadRequest
            
            courses.append(item[0])
            serializer = CartItemSerializer(courses, many=True)

            cart_total = Decimal(0,0)
            for item in serializer.data:
                cart_total += Decimal(item.get('price'))

            return Response(data={
                "cart_detail":serializer.data,
                'cart_total':cart_total
            }, status=status.HTTP_200_OK)
            
class CourseStudyView(APIView):
    def get(self, request, course_uuid):

        try:
            Course.objects.get(course_uuid=course_uuid)
        except Course.DoesNotExist:
            return HttpResponseBadRequest("Course does not exist")
        
        user_course = request.user.paid_course.filter(course_uuid=course_uuid)

        if not user_course:
            return HttpResponseBadRequest("user does not own this course")
        
        serializer = CoursePaidSerializer(user_course, many=True)

        return Response(serializer.data, status=status.HTTP_200_OK)
