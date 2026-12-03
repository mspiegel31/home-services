#!/usr/bin/env python3
"""Generate the Portainer environment values for the SearXNG stack."""

import secrets

print("Paste this entry into Portainer's stack environment-variable UI:\n")
print(f"SEARXNG_SECRET={secrets.token_hex(32)}")
