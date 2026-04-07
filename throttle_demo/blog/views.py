from django.shortcuts import render
from rest_framework import generics, permissions
from rest_framework.throttling import ScopedRateThrottle
from .models import Post
from .serializers import PostSerializer
from .throttles import CustomPostThrottle


class PostListView(generics.ListAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [permissions.AllowAny]
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = 'list'


class PostCreateView(generics.CreateAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [permissions.IsAuthenticated]
    throttle_classes = [ScopedRateThrottle, CustomPostThrottle]
    throttle_scope = 'create'