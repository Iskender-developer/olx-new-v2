
from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name


class Listing(models.Model):

    class Condition(models.TextChoices):
        NEW = 'new', 'New'
        USED = 'used', 'Used'

    class Storage(models.IntegerChoices):
        GB_16 = 16, '16 GB'
        GB_32 = 32, '32 GB'
        GB_64 = 64, '64 GB'
        GB_128 = 128, '128 GB'
        GB_256 = 256, '256 GB'
        GB_512 = 512, '512 GB'
        GB_1024 = 1024, '1024 GB'

    class RAM(models.IntegerChoices):
        GB_4 = 4, '4 GB'
        GB_8 = 8, '8 GB'
        GB_16 = 16, '16 GB'
        GB_32 = 32, '32 GB'

    title = models.CharField(max_length=255)
    seller = models.ForeignKey(
        'accounts.SellerProfile',
        on_delete=models.CASCADE,
        related_name='listings'
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name='listings'
    )
    product_image = models.ImageField(upload_to='listings/')
    price = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )
    condition = models.CharField(
        max_length=10,
        choices=Condition.choices,
        default=Condition.USED
    )
    storage = models.PositiveIntegerField(
        choices=Storage.choices,
        blank=True,
        null=True
    )
    ram = models.PositiveIntegerField(
        choices=RAM.choices,
        blank=True,
        null=True
    )
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
