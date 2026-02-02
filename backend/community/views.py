from rest_framework.views import APIView
from rest_framework.response import Response
from django.utils.timezone import now
from django.db.models import Sum
from datetime import timedelta
from .models import Post, KarmaTransaction
from .serializers import PostSerializer

class FeedView(APIView):
    def get(self, request):
        posts = Post.objects.prefetch_related('comments__replies')
        return Response(PostSerializer(posts, many=True).data)

class LeaderboardView(APIView):
    def get(self, request):
        since = now() - timedelta(hours=24)
        data = (
            KarmaTransaction.objects
            .filter(created_at__gte=since)
            .values('user__username')
            .annotate(total=Sum('points'))
            .order_by('-total')[:5]
        )
        return Response(data)
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.contrib.auth.models import User
from .models import Post, Like, KarmaTransaction

@api_view(["POST"])
def like_post(request, post_id):
    # temporary user (until auth is added)
    user = User.objects.first()

    Like.objects.get_or_create(
        user=user,
        post_id=post_id
    )

    KarmaTransaction.objects.create(
        user=user,
        points=1
    )

    return Response({"status": "liked"})
