"""Identity constants. Standard library only.

The TUI imports this module, not ``engine.py``, so reading the provider's
display name never pulls in the provider's SDK.
"""

PROVIDER_NAME = "Higgsfield"
PROVIDER_HOMEPAGE = "https://higgsfield.ai"
PLATFORM = "higgsfield"
API_KEY_ENV_VAR = "HIGGSFIELD_API_KEY"
API_KEY_PATTERN = r".+"
# Where Higgsfield can be reached and paid for; allowed values are "global" and "china".
SERVICE_REGIONS = ("global",)
# Two-letter ISO 3166-1 codes of countries the provider refuses.
REFUSED_COUNTRIES = ()
