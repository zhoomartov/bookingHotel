from django.urls import path, include
from .views import (UserViewSet, CountryAPIView, RoomDetailApiView, CustomLoginView,
                    HotelAPIView, HotelDetailAPIView, HotelImageViewSet, RoomListApiView, LogoutView,
                    RoomImageviewSet, ReviewViewSet, BookingViewSet,
                    RegisterView, CityAPIView, )
from rest_framework import routers

router = routers.DefaultRouter()
router.register(r'hotel_images', HotelImageViewSet, basename='hotel_images')
router.register(r'room_images', RoomImageviewSet, basename='room_images')
router.register(r'reviews', ReviewViewSet, basename='reviews')
router.register(r'bookings', BookingViewSet, basename='bookings')

urlpatterns = [
    path('', include(router.urls)),
    path('city/', CityAPIView.as_view(), name='city'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('country/', CountryAPIView.as_view(), name='country'),
    path('hotel/', HotelAPIView.as_view(), name='hotel'),
    path('hotel/<int:pk>/', HotelDetailAPIView.as_view(), name='hotel_detail'),
    path('room/', RoomListApiView.as_view(), name='rooms'),
    path('room/<int:pk>/', RoomDetailApiView.as_view(), name='room_detail'),
]
