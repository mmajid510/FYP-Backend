from django.urls import path
from .views import Login, Signup, ProductListingView, ProductPosting
from rest_framework_simplejwt.views import (
        TokenObtainPairView,
        TokenRefreshView,
    )

urlpatterns = [
    path('', Signup.as_view(), name='Signup'),
    path('login', Login.as_view(), name='Login'),
    path('ProductListing', ProductListingView.as_view(), name='productlisting'),
    path('ProductPosting', ProductPosting.as_view(), name='productposting'),

    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh')
]
