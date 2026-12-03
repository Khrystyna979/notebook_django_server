from django.db import models
from django.contrib.auth.models import User
from PIL import Image


# Extending User Model Using a One-To-One Link
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    avatar = models.ImageField(default='default_avatar.png', upload_to='profile_images')

    def __str__(self):
        return self.user.username

    # resizing images
    def save(self, *args, **kwargs):
        # Крок 1: Спочатку викликаємо стандартне збереження Django
        super().save(*args, **kwargs)

        # Крок 2: Відкриваємо завантажену картинку за допомогою бібліотеки Pillow
        img = Image.open(self.avatar.path)

        # Крок 3: Перевіряємо розміри в пікселях
        if img.height > 250 or img.width > 250:
            new_img = (250, 250)

            # Крок 4: Стискаємо картинку пропорційно, щоб вона вписалася в квадрат 250x250
            img.thumbnail(new_img)

            # Крок 5: Перезаписуємо файл на диску вже зменшеною копією
            img.save(self.avatar.path)
            
