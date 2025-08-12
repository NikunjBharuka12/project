from django.test import TestCase
from .models import Post

class PostModelTest(TestCase):

    def setUp(self):
        self.post = Post.objects.create(title="Test Post", content="This is a test post.")

    def test_post_creation(self):
        self.assertEqual(self.post.title, "Test Post")
        self.assertEqual(self.post.content, "This is a test post.")

    def test_post_str(self):
        self.assertEqual(str(self.post), "Test Post")

class PostViewTest(TestCase):

    def setUp(self):
        self.post = Post.objects.create(title="Test Post", content="This is a test post.")

    def test_post_list_view(self):
        response = self.client.get('/social_media_posts/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Post")

    def test_post_create_view(self):
        response = self.client.post('/social_media_posts/create/', {
            'title': 'New Post',
            'content': 'This is a new post.'
        })
        self.assertEqual(response.status_code, 302)  # Redirect after successful creation
        self.assertTrue(Post.objects.filter(title='New Post').exists())

    def test_post_update_view(self):
        response = self.client.post(f'/social_media_posts/{self.post.id}/edit/', {
            'title': 'Updated Post',
            'content': 'This is an updated post.'
        })
        self.assertEqual(response.status_code, 302)  # Redirect after successful update
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, 'Updated Post')

    def test_post_delete_view(self):
        response = self.client.post(f'/social_media_posts/{self.post.id}/delete/')
        self.assertEqual(response.status_code, 302)  # Redirect after successful deletion
        self.assertFalse(Post.objects.filter(id=self.post.id).exists())