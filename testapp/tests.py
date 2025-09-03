from django.test import TestCase
from .views import add_numbers


class FunctionTests(TestCase):
    """Test cases for simple functions."""
    
    def test_add_numbers(self):
        """Test the add_numbers function with various inputs."""
        self.assertEqual(add_numbers(2, 3), 5)   # ✅ Pass
        self.assertEqual(add_numbers(-1, 1), 0)  # ✅ Pass
        self.assertNotEqual(add_numbers(2, 2), 5)  # ✅ Pass
        
        # Additional test cases
        self.assertEqual(add_numbers(0, 0), 0)
        self.assertEqual(add_numbers(-5, -3), -8)
        self.assertEqual(add_numbers(10, -5), 5)


class ViewTests(TestCase):
    """Test cases for Django views."""
    
    def test_hello_view(self):
        """Test the hello view returns correct response."""
        response = self.client.get("/hello/")   # Assuming URL is /hello/
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Hello, Django!")