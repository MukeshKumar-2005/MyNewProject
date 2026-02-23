from django.dispatch import receiver
from django.contrib.auth.signals import user_logged_in
from allauth.socialaccount.models import SocialAccount
from .models import SocialProfileImage   # ✅ allowed here

@receiver(user_logged_in)
def store_social_image(sender, request, user, **kwargs):
    social_accounts = SocialAccount.objects.filter(user=user)

    for social in social_accounts:
        image_url = social.extra_data.get("picture")

        if image_url:
            SocialProfileImage.objects.update_or_create(
                user=user,
                provider=social.provider,
                defaults={"image_url": image_url}
            )
