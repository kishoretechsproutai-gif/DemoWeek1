from django.urls import path
from CoreApplication.views import RegisterView,LoginView,SaveShopifyCredentialsView,GetShopifyCredentialsView
from CoreApplication.views import shopify_webhook_view
# Demo Template urls
from CoreApplication.views import landing_page,register_page,login_page,dashboard_page,settings_page,master_datahub_page

urlpatterns = [
    path('Register/', RegisterView.as_view(),name="Register"), #Class based function so using .as_view()
    path('Login/',LoginView.as_view(),name="Login"), #Class based function so using .as_view()
    path('ShopifyDetails/',SaveShopifyCredentialsView.as_view(),name="ShopifyDetails"), #Stores Shopify token n link
    path('ShopifyDecryptDetails/',GetShopifyCredentialsView.as_view()),
    path("webhooks/<int:company_user_id>/<str:topic>/", shopify_webhook_view, name="shopify_webhook"),
    
    # Demo URLS
    path('LandingPage/',landing_page), #Demo Landing Page
    path('DemoRegister/',register_page,name="DemoRegister"), #Demo Register Page
    path('DemoLogin/',login_page,name="DemoLogin"), #Demo Login 
    path('DemoDashboard/',dashboard_page,name="DemoDashboard"), #Demo Dashboard Page
    path('DemoSettings/',settings_page,name="DemoSettings"), #Demo Settings Page
    path('DemoMasterDataHub/',master_datahub_page,name="DemoMasterDataHub"), #Demo Master DataHub Page
]

