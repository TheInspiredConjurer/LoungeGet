from django.db import models
from airport.models import Airport
from lounge.models import Lounge
from terminal.models import Terminal
from amenity.models import Amenity


# Create your models here.
class CommonStats(models.Model):
    search_count = models.IntegerField(default=0)
    view_count = models.IntegerField(default=0)

    class Meta:
        abstract = True


class AirportStats(CommonStats):
    airport = models.OneToOneField(
        Airport, on_delete=models.CASCADE, related_name="airportstats"
    )

    def __str__(self):
        return f"Airport: {self.airport.airport_name} Stats"


class LoungeStats(CommonStats):
    lounge = models.OneToOneField(
        Lounge, on_delete=models.CASCADE, related_name="loungestats"
    )

    def __str__(self):
        return f"Lounge: {self.lounge.lounge_name} Stats"


class TerminalStats(CommonStats):
    terminal = models.OneToOneField(
        Terminal, on_delete=models.CASCADE, related_name="terminalstats"
    )

    def __str__(self):
        return f"Terminal: {self.terminal.terminal_name} Stats"


class AmenityStats(CommonStats):
    amenity = models.OneToOneField(
        Amenity, on_delete=models.CASCADE, related_name="amenitystats"
    )

    def __str__(self):
        return f"Amenity: {self.amenity.amenity_name} Stats"
