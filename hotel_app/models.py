from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator
from phonenumber_field.modelfields import PhoneNumberField



class Country(models.Model):
    country_name = models.CharField(max_length=38, unique=True)

    def __str__(self):
        return self.country_name


class UserProfile(AbstractUser):
    user_image = models.ImageField(null=True, blank=True)
    age = models.PositiveIntegerField(validators=[
        MinValueValidator(18),
        MaxValueValidator(85)
    ],null=True, blank=True)
    phone_number = PhoneNumberField(null=True, blank=True)
    STATUS_BOOK = (
        ('client', 'client'),
        ('owner', 'owner')
    )
    status = models.CharField(max_length=15, choices=STATUS_BOOK, default='client')
    created_date = models.DateField(auto_now_add=True)
    country = models.ForeignKey(Country, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f'{self.first_name} {self.last_name}'


class City(models.Model):
    country = models.ForeignKey(Country, on_delete=models.CASCADE)
    city_name = models.CharField(max_length=38, unique=True)
    city_image = models.ImageField(null=True, blank=True)

    def __str__(self):
        return self.city_name


class Hotel(models.Model):
    hotel_name = models.CharField(max_length=40)
    hotel_address = models.CharField(max_length=100)
    hotel_description = models.TextField()
    hotel_stars = models.IntegerField(choices=[(i, str(i))for i in range(1, 6)], default=5)
    phone_number = PhoneNumberField()
    country = models.ForeignKey(Country, on_delete=models.CASCADE)
    city = models.ForeignKey(City, on_delete=models.CASCADE)
    all_inclusive = models.BooleanField(default=False)
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return f'{self.hotel_name} {self.city.city_name} {self.country.country_name}'

    def get_avg_rating(self):
        ratings = self.review_connect_hotel.all()
        if ratings.exists():
            return round(sum([i.rating_hotel for i in ratings]) / ratings.count(), 1)
        return 0

    def get_count_review(self):
        return self.review_connect_hotel.count()


class HotelImages(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='images_connect_hotel')
    hotel_image = models.ImageField(upload_to='hotel_images/', null=True, blank=True)

    def __str__(self):
        return f'{self.hotel.hotel_name} {self.hotel_image.name}'


class Room(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE)
    room_number = models.PositiveIntegerField()
    ROOM_STATUS = (
        ('available', 'available'),
        ('occupied', 'occupied'),
        ('reserved', 'reserved'),
    )
    room_booking = models.CharField(max_length=10, choices=ROOM_STATUS, default='available')
    room_video = models.FileField(upload_to='room_video/', null=True, blank=True)
    room_price = models.DecimalField(max_digits=6, decimal_places=2)
    room_description = models.TextField()

    def __str__(self):
        return f'{self.room_number} {self.hotel.hotel_name}'


class RoomImages(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    room_images = models.ImageField(upload_to='room_images/')

    def __str__(self):
        return f'{self.room} {self.room_images.name}'


class Review(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE,
                              related_name='review_connect_hotel')
    room = models.ForeignKey(Room, on_delete=models.CASCADE, null=True, blank=True,
                             related_name='review_connect_room')
    text = models.TextField()
    rating_hotel = models.PositiveIntegerField(choices=[(i, str(i)) for i in range(1, 11)])
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user} {self.rating_hotel} {self.created_date}'


class Booking(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    check_in_date = models.DateField()
    check_out_date = models.DateField()

    def __str__(self):
        return f'{self.user}  {self.room}  {self.check_in_date}  {self.check_out_date}'
