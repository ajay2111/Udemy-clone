from django.contrib import admin
from django.conf import settings
from django.urls import path, include
from django.conf.urls.static import static
from .views import CoursesHomeView, CourseDetailPage, CourseSearch, SearchCourse, AddComment,GetCartDeatilView, CourseStudyView

urlpatterns = [
    path('home/', CoursesHomeView.as_view(), name='course-home'),
    path('detail/<uuid:course_uuid>/', CourseDetailPage.as_view(), name='detail-page'),
    path('<uuid:sector_uuid>/', CourseSearch.as_view(), name='course-view'),
    path("search/<str:search_term>/",SearchCourse.as_view()),
    path("comment/<course_uuid>/",AddComment.as_view()),
    path("cart/",GetCartDeatilView.as_view()),   
    path("study/<uuid:course_uuid>/",CourseStudyView.as_view()),
]




