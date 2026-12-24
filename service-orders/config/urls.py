from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from orders import views
urlpatterns = [path("",views.order_list,name="orders"),path("orders/new/",views.create_order,name="create_order"),path("orders/<int:pk>/complete/",views.complete_order,name="complete_order"),path("accounts/login/",LoginView.as_view(template_name="orders/login.html"),name="login"),path("accounts/logout/",LogoutView.as_view(next_page="login"),name="logout")]
