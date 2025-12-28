"""phpIPAM API modules."""

from .addresses import AddressesModule
from .devices import DevicesModule
from .locations import LocationsModule
from .nameservers import NameserversModule
from .prefixes import PrefixesModule
from .sections import SectionsModule
from .subnets import SubnetsModule
from .tools import ToolsModule
from .vlans import VlansModule
from .vrfs import VrfsModule

__all__ = [
    "AddressesModule",
    "DevicesModule",
    "LocationsModule",
    "NameserversModule",
    "PrefixesModule",
    "SectionsModule",
    "SubnetsModule",
    "ToolsModule",
    "VlansModule",
    "VrfsModule",
]
