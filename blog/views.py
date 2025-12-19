from django.views.generic import ListView, DetailView
from .models import Post


class PostListView(ListView):
    model = Post
    template_name = 'blog/post_list.html'
    context_object_name = 'posts'
    ordering = ['-created_at']

    def get_queryset(self):
        return (
            Post.objects
            .select_related('author', 'author__profile')
            .all()
        )


class PostDetailView(DetailView):
    model = Post
    template_name = 'blog/post_detail.html'
    context_object_name = 'post'
    pk_url_kwarg = 'post_id'

    def get_queryset(self):
        return (
            Post.objects
            .select_related('author')
            .prefetch_related(
                'comments__user',
                'tags'
            )
        )