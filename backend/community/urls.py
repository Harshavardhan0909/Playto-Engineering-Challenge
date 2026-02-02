from django.urls import path
from .views import FeedView, LeaderboardView

urlpatterns = [
    path('feed/', FeedView.as_view(), name='feed'),
    path('leaderboard/', LeaderboardView.as_view(), name='leaderboard'),
]
