from rest_framework import serializers
from .models import (
    Country, UserProfile, City,
    Hotel, HotelImages,
    Room, RoomImages,
    Review, Booking
)
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class CountrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['id', 'country_name']


class CitySerializer(serializers.ModelSerializer):
    country = CountrySerializer(read_only=True)

    class Meta:
        model = City
        fields = ['id', 'city_name', 'country']


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('id', 'username', 'email', 'password', 'first_name', 'last_name',
                  'age', 'user_image', 'phone_number', 'status', 'created_date', 'country')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'id': instance.id,
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class HotelImagesSerializer(serializers.ModelSerializer):
    class Meta:
        model = HotelImages
        fields = ['hotel_image']


class RoomImagesSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomImages
        fields = ['room_images']


class ReviewsSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField()

    class Meta:
        model = Review
        fields = ('id', 'user', 'hotel', 'room', 'text', 'rating_hotel', 'created_date')


class HotelListSerializer(serializers.ModelSerializer):
    avg_rating = serializers.SerializerMethodField()
    hotel_image = HotelImagesSerializer(read_only=True)

    class Meta:
        model = Hotel
        fields = ['id', 'hotel_name', 'hotel_image',  'avg_rating']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()


class HotelDetailSerializer(serializers.ModelSerializer):
    country = CountrySerializer(read_only=True)
    city = CitySerializer(read_only=True)
    hotel_image = HotelImagesSerializer(many=True, read_only=True)
    avg_rating = serializers.SerializerMethodField()
    count_review = serializers.SerializerMethodField()

    class Meta:
        model = Hotel
        fields = ['hotel_stars', 'hotel_name', 'hotel_address',
                  'city', 'country', 'hotel_image', 'hotel_description',
                  'phone_number', 'all_inclusive', 'avg_rating', 'count_review']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_review(self, obj):
        return obj.get_count_review()

class HotelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hotel
        fields = ['hotel_name', ]



class RoomListSerializer(serializers.ModelSerializer):
    hotel = HotelSerializer(read_only=True)

    class Meta:
        model = Room
        fields = ['id', 'room_number', 'room_price', 'room_booking', 'hotel']



class RoomDetailSerializer(serializers.ModelSerializer):
    images = RoomImagesSerializer(many=True, read_only=True)
    hotel = HotelListSerializer(read_only=True)

    class Meta:
        model = Room
        fields = ['images', 'hotel', 'room_number', 'room_booking', 'room_video',
                  'room_price', 'room_description']



class RoomSerializer(serializers.ModelSerializer):
    hotel =HotelSerializer(read_only=True)

    class Meta:
        model = Room
        fields = ['hotel', 'room_number']


class UserNameSerializer(serializers.ModelSerializer):

    class Meta:
        model = UserProfile
        fields = ['first_name', ]

class BookingSerializer(serializers.ModelSerializer):
    hotel = HotelSerializer(read_only=True)
    room = RoomSerializer(read_only=True)
    user = UserNameSerializer(read_only=True)

    class Meta:
        model = Booking
        fields = ['user', 'hotel', 'room',
                  'check_in_date', 'check_out_date']

class UserProfileSerializer(serializers.ModelSerializer):
    country = CountrySerializer(read_only=True)

    class Meta:
        model = UserProfile
        fields = ['id', 'username', 'first_name', 'last_name', 'email', 'age', 'user_image', 'phone_number', 'status',
                  'created_date', 'country']


