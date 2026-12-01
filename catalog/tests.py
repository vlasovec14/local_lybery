from datetime import date, timedelta

from django.test import TestCase
from django.urls import reverse

from .models import Author, Book, Genre
from .forms import RenewBookForm


class BookModelTest(TestCase):

    @classmethod
    def setUpTestData(cls):
        cls.author = Author.objects.create(
            first_name='Александр',
            last_name='Пушкин'
        )

        cls.genre = Genre.objects.create(
            name='Роман'
        )

        cls.book = Book.objects.create(
            title='Тестовая книга',
            author=cls.author,
            summary='Описание тестовой книги',
            isbn='1234567890123'
        )

        cls.book.genre.add(cls.genre)

    def test_book_title(self):
        self.assertEqual(
            str(self.book),
            'Тестовая книга'
        )

    def test_author_name(self):
        self.assertEqual(
            str(self.author),
            'Пушкин, Александр'
        )

    def test_book_list(self):
        response = self.client.get(reverse('books'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Тестовая книга')

    def test_book_detail(self):
        response = self.client.get(
            reverse('book-detail', args=[self.book.pk])
        )

        self.assertEqual(response.status_code, 200)


class RenewBookFormTest(TestCase):

    def test_date_in_past(self):
        form = RenewBookForm(data={
            'renewal_date': date.today() - timedelta(days=1)
        })

        self.assertFalse(form.is_valid())

    def test_valid_date(self):
        form = RenewBookForm(data={
            'renewal_date': date.today() + timedelta(days=14)
        })

        self.assertTrue(form.is_valid())

    def test_date_too_far(self):
        form = RenewBookForm(data={
            'renewal_date': date.today() + timedelta(weeks=5)
        })

        self.assertFalse(form.is_valid())