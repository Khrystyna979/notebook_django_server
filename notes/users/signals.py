from django.db.models.signals import post_save  # Імпортуємо подію "після збереження"
from django.contrib.auth.models import User     # Імпортуємо Відправника (Sender)
from django.dispatch import receiver            # Імпортуємо декоратор-"слухач"
from .models import Profile                     # Імпортуємо модель профілю


# 1. Створюємо профіль автоматично, коли створюється користувач
@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)

# 2. Автоматично зберігаємо профіль, коли оновлюються дані користувача
@receiver(post_save, sender=User)
def save_profile(sender, instance, **kwargs):
    instance.profile.save()


