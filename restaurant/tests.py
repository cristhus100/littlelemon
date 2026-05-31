from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from django.contrib.auth.models import User
from .models import MenuItem, Booking


class MenuItemTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', password='testpass123')
        self.client.force_authenticate(user=self.user)
        MenuItem.objects.create(title="Pizza Margherita", price=12.50, inventory=10)
        MenuItem.objects.create(title="Pasta Carbonara", price=15.00, inventory=5)

    def test_get_menu_items(self):
        """Test GET /api/menu/ returns all menu items"""
        response = self.client.get('/api/menu/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)

    def test_create_menu_item(self):
        """Test POST /api/menu/ creates a new menu item"""
        data = {"title": "Tiramisu", "price": 8.50, "inventory": 7}
        response = self.client.post('/api/menu/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(MenuItem.objects.count(), 3)

    def test_menu_item_str(self):
        """Test the string representation of MenuItem"""
        item = MenuItem.objects.get(title="Pizza Margherita")
        self.assertEqual(str(item), "Pizza Margherita : 12.50")


class BookingTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='bookinguser', password='testpass123')
        self.client.force_authenticate(user=self.user)

    def test_create_booking(self):
        """Test POST /api/bookings/ creates a booking"""
        data = {
            "name": "John Doe",
            "no_of_guests": 4,
            "booking_date": "2026-06-15T19:00:00Z"
        }
        response = self.client.post('/api/bookings/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Booking.objects.count(), 1)
        self.assertEqual(Booking.objects.first().user, self.user)

    def test_get_bookings(self):
        """Test GET /api/bookings/ returns bookings"""
        Booking.objects.create(
            name="Jane Doe", no_of_guests=2,
            booking_date="2026-06-16T20:00:00Z", user=self.user
        )
        response = self.client.get('/api/bookings/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_unauthenticated_cannot_create_booking(self):
        """Test that unauthenticated users cannot create bookings"""
        self.client.force_authenticate(user=None)
        data = {
            "name": "Hacker",
            "no_of_guests": 2,
            "booking_date": "2026-06-15T19:00:00Z"
        }
        response = self.client.post('/api/bookings/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
