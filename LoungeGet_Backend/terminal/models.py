from django.db import models
import uuid

from airport.models import Airport

# Create your models here.


class Terminal(models.Model):
    TERMINAL_TYPE_CHOICES = [
        ("DOMESTIC", "Domestic Terminal"),
        ("INTERNATIONAL", "International Terminal"),
        ("MIXED", "Mixed Terminal"),
    ]
    terminal_id = models.BigAutoField(
        primary_key=True, editable=False, verbose_name="Terminal ID"
    )
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Last Updated")
    terminal_name = models.CharField(max_length=255, verbose_name="Terminal Name")
    terminal_code = models.CharField(max_length=10, verbose_name="Terminal Code")
    terminal_type = models.CharField(
        max_length=30, choices=TERMINAL_TYPE_CHOICES, verbose_name="Terminal Type"
    )
    terminal_description = models.TextField(
        null=True, verbose_name="Terminal Description"
    )
    airport = models.ForeignKey(
        Airport,
        on_delete=models.CASCADE,
        related_name="terminals",
        verbose_name="Airport",
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")

    class Meta:
        db_table = "terminal"
        ordering = ["terminal_name"]

    def __str__(self) -> str:
        return f"Terminal: {self.terminal_name}"


class TerminalImage(models.Model):
    terminal_image_id = models.BigAutoField(
        primary_key=True, editable=False, verbose_name="Terminal Image ID"
    )
    terminal = models.ForeignKey(
        Terminal,
        on_delete=models.CASCADE,
        related_name="images",
        verbose_name="Terminal ID",
    )
    terminal_image_alt_text = models.CharField(
        max_length=255, null=True, verbose_name="Terminal Image Alternative Text"
    )
    terminal_image_s3_key = models.CharField(
        max_length=512, null=True, verbose_name="Terminal Image Amazon S3 Key"
    )
    terminal_image_order = models.PositiveSmallIntegerField(
        default=1, verbose_name="Terminal Image Order"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created")

    class Meta:
        db_table = "terminal_images"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.terminal.terminal_name} - Image {self.terminal_image_order}"
