from rest_framework.response import Response
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.tokens import RefreshToken
from .filters import HotelFilter, RoomFilter

from .models import UserProfile, Hotel, Room, Review, Booking, Country, HotelImages, RoomImages, City
from .serializers import (CountrySerializer, CitySerializer,UserSerializer,LoginSerializer,
                          HotelImagesSerializer,RoomImagesSerializer,ReviewsSerializer,
                          HotelListSerializer, HotelDetailSerializer, HotelSerializer,RoomListSerializer,
                          RoomDetailSerializer, RoomSerializer, BookingSerializer, UserProfileSerializer)

from rest_framework import viewsets, generics,filters, permissions, status
from django_filters.rest_framework import DjangoFilterBackend
from .permissions import CheckUser

class RegisterView(generics.CreateAPIView):
    serializer_class = UserSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class CustomLoginView(TokenObtainPairView):
    serializer_class = LoginSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        try:
            serializer.is_valid(raise_exception=True)
        except Exception:
            return Response({"detail": "Неверные учетные данные"}, status=status.HTTP_401_UNAUTHORIZED)

        user = serializer.validated_data
        return Response(serializer.data, status=status.HTTP_200_OK)


class LogoutView(generics.GenericAPIView):
    def post(self, request, *args, **kwargs):
        try:
            refresh_token = request.data["refresh"]
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response(status=status.HTTP_205_RESET_CONTENT)
        except Exception:
            return Response(status=status.HTTP_400_BAD_REQUEST)


class UserViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer
    permission_classes = [CheckUser]

    def get_queryset(self):
        return UserProfile.objects.filter(id=self.request.user.id)

class HotelImageViewSet(viewsets.ModelViewSet):
    queryset = HotelImages.objects.all()
    serializer_class = HotelImagesSerializer


class RoomImageviewSet(viewsets.ModelViewSet):
    queryset = RoomImages.objects.all()
    serializer_class = RoomImagesSerializer

class HotelAPIView(generics.ListAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelListSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = HotelFilter
    search_fields = ['country', 'all_inclusive']
    ordering_fields = ['hotel_name']
    permission_classes = [CheckUser]


class HotelDetailAPIView(generics.RetrieveAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelDetailSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class CountryAPIView(generics.ListAPIView):
    queryset = Country.objects.all()
    serializer_class = CountrySerializer


class CityAPIView(generics.ListAPIView):
    queryset = City.objects.all()
    serializer_class = CitySerializer


class RoomListApiView(generics.ListAPIView):
    queryset = Room.objects.all()
    serializer_class = RoomListSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = RoomFilter
    search_fields = ['room_number']
    ordering_fields = ['room_number']
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class RoomDetailApiView(generics.RetrieveAPIView):
    queryset = Room.objects.all()
    serializer_class = RoomDetailSerializer


class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewsSerializer


class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer