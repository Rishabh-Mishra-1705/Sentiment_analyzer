from django.test import TestCase, Client
from django.urls import reverse


class PredictionViewTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.url = reverse('predict')

    def test_valid_prediction(self):
        response = self.client.post(self.url, {'text': 'I absolutely love this product!'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Result')

    def test_empty_input(self):
        response = self.client.post(self.url, {'text': ''})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Please enter some text')

    def test_whitespace_only_input(self):
        response = self.client.post(self.url, {'text': '   '})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Please enter some text')

    def test_large_text_input(self):
        long_text = "great product " * 500  # far exceeds max_length
        response = self.client.post(self.url, {'text': long_text})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'too long')

    def test_special_characters(self):
        response = self.client.post(self.url, {'text': '!!! @#$% ??? 😀😀😀'})
        self.assertEqual(response.status_code, 200)