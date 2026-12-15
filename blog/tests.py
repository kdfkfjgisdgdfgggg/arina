from django.test import TestCase
from django.urls import reverse

from .models import GuestbookEntry


class GuestbookTests(TestCase):
    def test_only_checked_entries_are_visible(self):
        GuestbookEntry.objects.create(
            full_name='Скрытый автор',
            email='hidden@example.com',
            text='Этот отзыв ещё не проверен',
            is_checked=False,
        )
        GuestbookEntry.objects.create(
            full_name='Мария Соколова',
            email='maria@example.com',
            text='Проверенный отзыв виден всем',
            is_checked=True,
        )

        response = self.client.get(reverse('guestbook'))

        self.assertContains(response, 'Проверенный отзыв виден всем')
        self.assertContains(response, 'Мария Соколова')
        self.assertNotContains(response, 'Этот отзыв ещё не проверен')
        self.assertNotContains(response, 'hidden@example.com')
        self.assertNotContains(response, 'Скрытый автор')

    def test_new_entry_is_saved_unchecked(self):
        response = self.client.post(reverse('guestbook'), {
            'full_name': 'Иван Петров',
            'email': 'ivan@example.com',
            'text': 'Тихий и точный блог.',
            'is_checked': 'on',
        })

        self.assertRedirects(response, reverse('guestbook'))
        entry = GuestbookEntry.objects.get()
        self.assertEqual(entry.full_name, 'Иван Петров')
        self.assertFalse(entry.is_checked)

        page = self.client.get(reverse('guestbook'))
        self.assertNotContains(page, 'Тихий и точный блог.')
