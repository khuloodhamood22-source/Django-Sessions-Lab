from django.urls import path
from main.views import index as index_view
from main.views import example_for_redirect, tutorial, setcookie, showcookie, delete_co, inf1, inf2, cookie_session, cookie_delete, create_session, access_session, delete_session
from django.views.generic.base import RedirectView

urlpatterns = [
    path('index/', index_view, name='index'),
    path('redirect/', example_for_redirect, name='redirect'),

    path('djangotutor/', tutorial.as_view()),
    path('urfu/', RedirectView.as_view(url='https://urfu.ru/')),

    path('inf1', inf1),
    path('inf2', inf2),

    path('setcookie', setcookie),
    path('getcookie', showcookie),
    path('delcookie', delete_co),
    path('testcookie/', cookie_session),
    path('deletecookie/', cookie_delete),
    path('create/', create_session),
path('access', access_session),
path('delete', delete_session),
]