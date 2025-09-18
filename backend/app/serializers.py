from django.contrib.auth.models import User
from rest_framework import serializers
from django.contrib.auth import authenticate
from rest_framework.exceptions import ValidationError
from .models import ProductListing
# from .models import EventsModel, UserProfile, TicketBooking, TicketCategory
# from django.db.models import Sum


# this serializer is for signup which is using Django's built-in User
class SignupSerializer(serializers.ModelSerializer):
    # setting the password to be write only
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        # including these two fields from Django's built-in User model
        fields = ['username', 'password']

    # overriding create function for validating username, password. and also for password hashing
    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password']
        )
        # returning user with password hashing
        return user
    
# this serializer is for login of a user which is using Django's built-in model
class LoginSerializer(serializers.ModelSerializer):
    # asking for username and password whereas password is write only
    username=serializers.CharField()
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'password']

    def validate(self, attrs):
        username = attrs.get('username')
        password = attrs.get('password')
        
        # authenticating the user with provided credentials
        user = authenticate(username=username, password=password)

        # if user does not exist in database then this error will be raised
        if not user:
            raise ValidationError('User does not exist')
        # if user is inactive (blocked by admin or something) then this error will be raised
        if not user.is_active:
            raise ValidationError('User is not active')
        # but if user is both active and stored in database (already signed up) then validate the user
        if user and user.is_active:
            attrs['user'] = user
            return attrs
        

class ProductListingModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductListing
        fields = '__all__'

    def validate(self, attrs):
        status=attrs.get('status')
        if status not in ['active', 'inactive', 'sold out']:
            raise ValidationError('Status must be either active or inactive')
            # if status == 'inactive':
            #     attrs['number_of_reviews'] = 0
            #     attrs['rating'] = 0.0
            # elif status == 'sold out':
            #     attrs['competitor_price'] = 0.0
            #     attrs['number_of_reviews'] = 0
            #     attrs['price'] = 0
            #     attrs['rating'] = 0.0

        return attrs