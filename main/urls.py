from django.urls import path
from .views import (home, new_detail, new_by_categories, add_new, update_new, delete_new, 
                    update_category, delete_category, save_comment, update_comment, delete_comment)

urlpatterns = [
    path('', home, name='home'),
    path('new/add/', add_new, name='add_new'),

    path('new/<int:new_id>/comment/add/', save_comment, name='save_comment'),
    path('new/<int:new_id>/comment/<int:comment_id>/update/', update_comment, name='update_comment'),
    path('new/<int:new_id>/comment/<int:comment_id>/delete/', delete_comment, name='delete_comment'),


    path('new/<int:new_id>/', new_detail, name='detail'),
    path('new/<int:new_id>/update/', update_new, name='update_new'),
    path('new/<int:new_id>/delete/', delete_new, name='delete_new'),
    path('category/<int:category_id>/', new_by_categories, name='category_new'),
    path('category/<int:category_id>/update/', update_category, name='update_category'),
    path('category/<int:category_id>/delete/', delete_category, name='delete_category'),
]