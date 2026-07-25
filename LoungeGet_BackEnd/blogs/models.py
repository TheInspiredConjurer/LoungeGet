from django.db import models
import uuid

from accounts.models import Profile

# Create your models here.


class BlogCategory(models.Model):
    blog_category_id = models.SmallAutoField(
        primary_key=True, editable=False, verbose_name="Blog Category ID"
    )
    category_name = models.CharField(max_length=255, verbose_name="Category Name")
    category_description = models.TextField(
        verbose_name="Category Description", null=True, blank=True
    )
    category_image_alt_text = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        verbose_name="Blog Category Image Alternative Text",
    )
    category_image_s3_key = models.CharField(
        max_length=512,
        null=True,
        blank=True,
        verbose_name="Blog Category Image Amazon S3 Key",
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Updated")

    class Meta:
        db_table = "blog_category"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"Blog Category: {self.category_name}"


class BlogPost(models.Model):
    blog_id = models.UUIDField(
        primary_key=True, default=uuid.uuid7, editable=False, verbose_name="Blog ID"
    )
    author = models.ForeignKey(
        Profile,
        on_delete=models.SET_NULL,
        related_name="blog_posts",
        verbose_name="Profile",
        null=True,
    )
    blog_title = models.CharField(max_length=255, verbose_name="Blog Title")
    blog_content = models.TextField(verbose_name="Blog Content", null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Updated")
    category = models.ManyToManyField(
        BlogCategory,
        related_name="blog_posts",
        verbose_name="Blog Category",
        through="BlogAndCategoryThrough",
    )

    class Meta:
        db_table = "blogs"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f'Blog "{self.blog_title}" - {self.author.first_name} {self.author.middle_name} {self.author.last_name}'


class BlogPostImage(models.Model):
    blogpost_image_id = models.BigAutoField(
        primary_key=True, editable=False, verbose_name="Blog Post Image ID"
    )
    blog = models.ForeignKey(
        BlogPost,
        on_delete=models.CASCADE,
        related_name="images",
        verbose_name="Blog Post ID",
    )
    blogpost_image_alt_text = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        verbose_name="Amenity Image Alternative Text",
    )
    blogpost_image_s3_key = models.CharField(
        max_length=512,
        null=True,
        blank=True,
        verbose_name="Amenity Image Amazon S3 Key",
    )
    blogpost_image_order = models.PositiveSmallIntegerField(
        default=1, verbose_name="Amenity Image Order"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")

    class Meta:
        db_table = "blogpost_images"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.blog.blog_title} - Image {self.blogpost_image_order}"


class BlogAndCategoryThrough(models.Model):
    blog = models.ForeignKey(BlogPost, on_delete=models.CASCADE)
    blog_category = models.ForeignKey(BlogCategory, on_delete=models.CASCADE)
