from django.contrib.auth.models import User
from django.test import Client, TestCase
from django.urls import reverse

from accounts.models import UserProfileInfo


class AuthenticationAndProfileTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.username = 'testpatient'
        self.email = 'testpatient@example.com'
        self.password = 'StrongPass123!'

    def test_public_routes_render(self):
        login_resp = self.client.get(reverse('user_login'))
        self.assertEqual(login_resp.status_code, 200)
        self.assertContains(login_resp, 'Login Now')

        about_resp = self.client.get(reverse('about'))
        self.assertEqual(about_resp.status_code, 200)
        self.assertContains(about_resp, 'About Us')

        reg_resp = self.client.get(reverse('accounts:register'))
        self.assertEqual(reg_resp.status_code, 200)
        self.assertContains(reg_resp, 'Sign Up')

        admin_resp = self.client.get('/admin/login/')
        self.assertEqual(admin_resp.status_code, 200)

    def test_registration_login_profile_and_logout_flow(self):
        # 1. Register a new user
        reg_resp = self.client.post(
            reverse('accounts:register'),
            {
                'username': self.username,
                'email': self.email,
                'password': self.password,
                'confirm_password': self.password,
            },
        )
        self.assertEqual(reg_resp.status_code, 302)
        self.assertEqual(reg_resp.url, reverse('user_login'))

        user = User.objects.get(username=self.username)
        profile = UserProfileInfo.objects.get(user=user)

        # 2. Invalid login returns error message without redirecting
        bad_login = self.client.post(
            reverse('user_login'),
            {'username': self.username, 'password': 'WrongPassword'},
        )
        self.assertEqual(bad_login.status_code, 200)
        self.assertContains(bad_login, 'Invalid login details supplied!')

        # 3. Valid login redirects to prediction page and sets session user_id
        login_resp = self.client.post(
            reverse('user_login'),
            {'username': self.username, 'password': self.password},
        )
        self.assertEqual(login_resp.status_code, 302)
        self.assertEqual(
            login_resp.url,
            reverse('predict:predict', kwargs={'pk': profile.pk}),
        )
        self.assertEqual(self.client.session.get('user_id'), profile.pk)

        # 4. Profile detail view renders cleanly
        profile_resp = self.client.get(
            reverse('accounts:profile', kwargs={'pk': profile.pk})
        )
        self.assertEqual(profile_resp.status_code, 200)
        self.assertContains(profile_resp, self.username)
        self.assertContains(profile_resp, self.email)

        # 5. Logout flushes session and redirects to login
        logout_resp = self.client.get(reverse('accounts:logout'))
        self.assertEqual(logout_resp.status_code, 302)
        self.assertEqual(logout_resp.url, reverse('user_login'))
        self.assertNotIn('user_id', self.client.session)

        # 6. Protected profile view redirects when logged out
        unauth_profile = self.client.get(
            reverse('accounts:profile', kwargs={'pk': profile.pk})
        )
        self.assertEqual(unauth_profile.status_code, 302)

    def test_profile_view_without_session_user_id(self):
        user = User.objects.create_user(
            username='adminlike', email='a@example.com', password=self.password
        )
        profile = UserProfileInfo.objects.create(user=user)
        self.client.force_login(user)  # does not set session['user_id']
        resp = self.client.get(
            reverse('accounts:profile', kwargs={'pk': profile.pk})
        )
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, 'adminlike')
