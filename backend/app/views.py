from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.generics import ListAPIView
from .serializers import  User, SignupSerializer, LoginSerializer
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.permissions import AllowAny
from .serializers import ProductListingModelSerializer
from .models import ProductListing
from rest_framework import status
from django.core.exceptions import ObjectDoesNotExist


# Create your views here.

class Signup(APIView):
    # as jwt authentication is applied globally this permission ensures that this route is public
    permission_classes=[AllowAny]
    def post(self, request):
        # request credentials from user for signing up
        data=request.data
        serializer=SignupSerializer(data=data)
        username=request.data.get('username')
        # if user with given username exists than return the response telling user already exits so you have to login
        if User.objects.filter(username=username).exists():
            return Response('User already exists, go to login')
        else:
            # when credentials passed, here it checked serializer is valid or not
            if serializer.is_valid():
                # if serializer is valid than save the serializer
                serializer.save()
                # crreate a user profile of a user using UserProfile model when he/she signs up 
                # UserProfile.objects.get_or_create(user=user)
                return Response(f'{username} signed in')
            return Response(serializer.errors)

# Route for Login for a user
class Login(APIView):
    # as jwt authentication is applied globally this permission ensures that this route is public
    permission_classes=[AllowAny]
    def post(self, request):
        # request credentials
        data = request.data
        # open serializer
        serializer = LoginSerializer(data=data)
        
        # if serialzer is valid
        if serializer.is_valid():
            # pass user to validated data
            user = serializer.validated_data['user']

            # generating refresh token for a user and returning it in response along with the role of user and access token
            refresh = RefreshToken.for_user(user)
            return Response({
                'message': f'{user.username} logged in successfully',

                'refresh': str(refresh),
                'access': str(refresh.access_token)
            })
        # else return errors which occurs
        return Response(serializer.errors, status=400)
    

class ProductListingView(ListAPIView):
    permission_classes = [AllowAny]
    queryset = ProductListing.objects.all()
    serializer_class = ProductListingModelSerializer


class ProductPosting(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        data=request.data
        serializer=ProductListingModelSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response('Product listed successfully', status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def patch(self, request):
        data = request.data
        product_id = data.get('id')
        print("DEBUG >>>", ProductListing)

        try:
            product = ProductListing.objects.get(id=product_id)
        except ObjectDoesNotExist:
            return Response({'error': 'Product not found'}, status=status.HTTP_404_NOT_FOUND)

        serializer = ProductListingModelSerializer(product, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({'message': 'Product updated successfully', 'data': serializer.data}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    


    def delete(self, request):
        product_id = request.data.get('id')
        product = ProductListing.objects.filter(id=product_id)
        if product.exists():
            product.delete()
            return Response({'message': 'Product deleted successfully'}, status=status.HTTP_200_OK)
        return Response({'error': 'Product not found'}, status=status.HTTP_404_NOT_FOUND)
