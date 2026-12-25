from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Choice, Question, Vote


class PollVotingTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='voter', password='test-password')
        self.question = Question.objects.create(question_text='Which language?', pub_date=timezone.now())
        self.one = Choice.objects.create(question=self.question, choice_text='Python')
        self.two = Choice.objects.create(question=self.question, choice_text='Java')
        self.vote_url = reverse('polls:vote', args=[self.question.pk])
        self.results_url = reverse('polls:results', args=[self.question.pk])

    def test_anonymous_vote_redirects_to_login(self):
        response = self.client.post(self.vote_url, {'choice': self.one.pk})
        self.assertRedirects(response, f"{reverse('login')}?next={self.vote_url}")
        self.assertFalse(Vote.objects.exists())

    def test_login_page_is_available(self):
        self.assertContains(self.client.get(reverse('login')), 'Sign in to vote')

    def test_authenticated_vote_and_results(self):
        self.client.force_login(self.user)
        response = self.client.post(self.vote_url, {'choice': self.one.pk})
        self.assertRedirects(response, self.results_url)
        self.assertEqual(Vote.objects.get(user=self.user, question=self.question).choice, self.one)
        choices = self.client.get(self.results_url).context['choices']
        self.assertEqual(dict((c.choice_text, c.vote_count) for c in choices), {'Python': 1, 'Java': 0})

    def test_repeat_vote_does_not_change_previous_choice(self):
        self.client.force_login(self.user)
        self.client.post(self.vote_url, {'choice': self.one.pk})
        self.client.post(self.vote_url, {'choice': self.two.pk})
        self.assertEqual(Vote.objects.filter(user=self.user, question=self.question).count(), 1)
        self.assertEqual(Vote.objects.get(user=self.user, question=self.question).choice, self.one)

    def test_vote_rejects_choice_from_other_question(self):
        self.client.force_login(self.user)
        another = Question.objects.create(question_text='Other', pub_date=timezone.now())
        invalid = Choice.objects.create(question=another, choice_text='Wrong poll')
        self.assertEqual(self.client.post(self.vote_url, {'choice': invalid.pk}).status_code, 400)
        self.assertFalse(Vote.objects.exists())

    def test_vote_rejects_missing_or_invalid_choice(self):
        self.client.force_login(self.user)
        for data in ({}, {'choice': 'invalid'}):
            self.assertEqual(self.client.post(self.vote_url, data).status_code, 400)
        self.assertFalse(Vote.objects.exists())

    def test_vote_requires_post(self):
        self.client.force_login(self.user)
        self.assertEqual(self.client.get(self.vote_url).status_code, 405)
