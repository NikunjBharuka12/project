# in social_media_posts/views.py

from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView
)
from .models import SocialMediaPost as Post
from .forms import PostForm

class PostListView(ListView):
    model = Post
    template_name = 'social_media_posts/post_list.html'
    context_object_name = 'posts'

class PostDetailView(DetailView):
    model = Post
    template_name = 'social_media_posts/post_detail.html'
    context_object_name = 'post'

class PostCreateView(CreateView):
    model = Post
    form_class = PostForm
    template_name = 'social_media_posts/post_form.html'
    success_url = reverse_lazy('social_media_posts:post_list')

class PostUpdateView(UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'social_media_posts/post_form.html'
    success_url = reverse_lazy('social_media_posts:post_list')

class PostDeleteView(DeleteView):
    model = Post
    template_name = 'social_media_posts/post_confirm_delete.html'
    success_url = reverse_lazy('social_media_posts:post_list')
    context_object_name = 'post'