from django.db import models

# Create your models here.
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Nom de la rubrique")
    slug = models.SlugField(unique=True)

    class Meta:
        verbose_name = "Rubrique"
        verbose_name_plural = "Rubriques"

    def __str__(self):
        return self.name


class Article(models.Model):
    title = models.CharField(max_length=200, verbose_name="Titre")
    slug = models.SlugField(unique=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Auteur")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='articles', verbose_name="Rubrique")
    image = models.ImageField(upload_to='articles/', verbose_name="Image d'illustration")
    excerpt = models.TextField(max_length=300, verbose_name="Extrait / Résumé")
    content = models.TextField(verbose_name="Contenu de l'article")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Date de publication")
    is_featured = models.BooleanField(default=False, verbose_name="Mettre à la une ?")

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Article"
        verbose_name_plural = "Articles"

    def __str__(self):
        return self.title


class Comment(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='comments')
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Auteur du commentaire")
    content = models.TextField(verbose_name="Commentaire")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Date d'envoi")

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Commentaire"
        verbose_name_plural = "Commentaires"

    def __str__(self):
        return f"Commentaire de {self.author.username} sur '{self.article.title}'"