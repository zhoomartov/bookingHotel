from .models import Hotel, Room, Review, City, Country
from modeltranslation.translator import TranslationOptions, register

@register(Room)
class RoomTranslationOptions(TranslationOptions):
    fields = ('room_description',)

@register(Review)
class ReviewsTranslationOptions(TranslationOptions):
    fields = ('text',)

@register(Hotel)
class HotelTranslationOptions(TranslationOptions):
    fields = ('hotel_name', 'hotel_description')

@register(City)
class CityTranslationOptions(TranslationOptions):
    fields = ('city_name',)

@register(Country)
class CountryTranslationOptions(TranslationOptions):
    fields = ('country_name',)
