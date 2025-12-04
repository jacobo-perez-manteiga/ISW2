from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

# Create your models here.
class Destination(models.Model):
	name = models.CharField(
		unique=True,
		null=False,
		blank=False,
		max_length=50
	)
	description = models.TextField(
		max_length=2000,
		null=False,
		blank=False
	)

	def __str__(self):
		return self.name

	def get_absolute_url(self):
		return f"/destination/{self.pk}"

	def average_rating(self):
		"""Calcula la puntuación media de las reviews del destino"""
		reviews = self.reviews.all()
		if reviews.count() == 0:
			return 0
		return sum(review.rating for review in reviews) / reviews.count()

class Cruise(models.Model):
    name = models.CharField(
        unique=True,
        max_length=50,
        null=False,
        blank=False,
    )
    description = models.TextField(
        max_length=2000,
        null=False,
        blank=False
    )
    destinations = models.ManyToManyField(
        Destination,
        related_name='cruises'
    )
    def __str__(self):
        return self.name

class InfoRequest(models.Model):
    name = models.CharField(
        max_length=50,
        null=False,
        blank=False,
    )
    email = models.EmailField()
    notes = models.TextField(
        max_length=2000,
        null=False,
        blank=False
    )
    cruise = models.ForeignKey(
        Cruise,
        on_delete=models.PROTECT
    )

class Review(models.Model):
    """Modelo para las reseñas de destinos"""
    destination = models.ForeignKey(
        Destination,
        on_delete=models.CASCADE,
        related_name='reviews'
    )
    reviewer_name = models.CharField(
        max_length=100,
        null=False,
        blank=False
    )
    rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        null=False,
        blank=False,
        help_text="Puntuación de 1 a 5"
    )
    comment = models.TextField(
        max_length=1000,
        null=True,
        blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.reviewer_name} - {self.destination.name} ({self.rating}/5)"

    class Meta:
        ordering = ['-created_at']
