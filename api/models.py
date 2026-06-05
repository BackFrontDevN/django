from django.db import models
from django.conf import settings

class Branch(models.Model):
	name = models.CharField(max_length=255)
	address = models.CharField(max_length=512, blank=True)

	class Meta:
		verbose_name = 'Филиал'
		verbose_name_plural = 'Филиалы'

	def __str__(self) -> str:
		return self.name


class Process(models.Model):
	name = models.CharField(max_length=255)
	branch = models.ForeignKey(Branch, related_name='processes', on_delete=models.CASCADE)

	class Meta:
		verbose_name = 'Процесс'
		verbose_name_plural = 'Процессы'

	def __str__(self) -> str:
		return f"{self.name} ({self.branch})"


class Deal(models.Model):
	title = models.CharField(max_length=255)
	amount = models.DecimalField(max_digits=12, decimal_places=2)
	created_at = models.DateTimeField(auto_now_add=True)
	process = models.ForeignKey(Process, related_name='deals', on_delete=models.CASCADE)
	client = models.ForeignKey(settings.AUTH_USER_MODEL, related_name='deals', on_delete=models.CASCADE)

	class Meta:
		verbose_name = 'Сделка'
		verbose_name_plural = 'Сделки'

	def __str__(self) -> str:
		return self.title
