from django.db import models
from django.urls import reverse

class Category(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    image = models.ImageField(upload_to='categories/%Y/%m/%d', blank=True)

    class Meta:
        verbose_name_plural = 'categories'

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('products:product_list_by_category', args=[self.slug])

class Product(models.Model):
    category = models.ForeignKey(Category, related_name='products', on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, db_index=True)
    description = models.TextField(blank=True)
    
    # --- SECCIÓN MARKETING DINÁMICA ---
    marketing_title = models.CharField(max_length=255, default="DISEÑO ROBUSTO Y ALTO RENDIMIENTO")
    detailed_description = models.TextField(blank=True, null=True)
    tech_image = models.ImageField(upload_to='products/tech/%Y/%m/%d', blank=True, null=True)
    marketing_extra_image = models.ImageField(upload_to='products/marketing/%Y/%m/%d', blank=True, null=True)
    
    # --- FICHA TÉCNICA DINÁMICA ---
    specs_title = models.CharField(max_length=255, default="FICHA TÉCNICA ESPECIALIZADA")
    specifications = models.TextField(blank=True, null=True)

    price = models.DecimalField(max_digits=10, decimal_places=2)
    discount_price = models.DecimalField(max_digits=10, decimal_places=2, default=0) 
    stock = models.PositiveIntegerField(default=0)
    available = models.BooleanField(default=True)
    image = models.ImageField(upload_to='products/%Y/%m/%d', blank=True)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('products:product_detail', args=[self.id, self.slug])

class ProductImage(models.Model):
    product = models.ForeignKey(Product, related_name='extra_images', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='products/extras/%Y/%m/%d')
    alt_text = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return f"Imagen extra para {self.product.name}"