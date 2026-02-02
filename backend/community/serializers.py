from rest_framework import serializers
from .models import Post, Comment

class RecursiveCommentSerializer(serializers.ModelSerializer):
    replies = serializers.SerializerMethodField()

    class Meta:
        model = Comment
        fields = ('id', 'author', 'content', 'replies')

    def get_replies(self, obj):
        return RecursiveCommentSerializer(obj.replies.all(), many=True).data

class PostSerializer(serializers.ModelSerializer):
    comments = RecursiveCommentSerializer(many=True, read_only=True)

    class Meta:
        model = Post
        fields = ('id', 'author', 'content', 'comments')
