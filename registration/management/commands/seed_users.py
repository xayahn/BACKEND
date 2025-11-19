from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from registration.models import UserRegistration

class Command(BaseCommand):
    help = "Create sample users (username == email) with password 'password123'"

    def handle(self, *args, **options):
        sample = [
            {"first_name": "Alice", "last_name": "Anderson", "email": "user1@example.com", "gender": "F"},
            {"first_name": "Bob", "last_name": "Baker", "email": "user2@example.com", "gender": "M"},
            {"first_name": "Charlie", "last_name": "Clark", "email": "user3@example.com", "gender": "O"},
        ]
        for s in sample:
            user, created = User.objects.get_or_create(username=s["email"], defaults={
                "first_name": s["first_name"],
                "last_name": s["last_name"],
                "email": s["email"],
            })
            if created:
                user.set_password("password123")
                user.save()
                self.stdout.write(self.style.SUCCESS(f"Created auth user {user.username}"))
            else:
                self.stdout.write(self.style.WARNING(f"Auth user {user.username} already exists"))

            # Mirror into UserRegistration
            ur, ur_created = UserRegistration.objects.get_or_create(email=s["email"], defaults={
                "first_name": s["first_name"],
                "last_name": s["last_name"],
                "gender": s["gender"],
            })
            if ur_created:
                self.stdout.write(self.style.SUCCESS(f"Created UserRegistration for {s['email']}"))
            else:
                self.stdout.write(self.style.WARNING(f"UserRegistration for {s['email']} already exists"))

        self.stdout.write(self.style.SUCCESS("Done seeding users."))