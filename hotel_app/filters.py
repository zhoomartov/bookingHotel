from .models import Hotel, Room
from django_filters.rest_framework import FilterSet

class HotelFilter(FilterSet):
    class Meta:
       model = Hotel
       fields = {
           'hotel_name': ['exact'],
           'city':['exact'],
       }


class RoomFilter(FilterSet):
    class Meta:
       model = Room
       fields = {
           'room_price': ['gt', 'lt']
       }