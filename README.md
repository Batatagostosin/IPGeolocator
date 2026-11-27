# IP Geolocator

A Python command-line tool that looks up an IP address without an API token and displays network and location details, including **IP**, **Hostname**, **City**, **Region**, **Country**, **Loc** (longitude and latitude), **Org**, **Postal**, and **Timezone**.

> **Alert:** This tool can and is advised to be paired with the **IP Logger** created earlier. Once the IP logger captures an incoming IP address, pass that IP into this geolocator to enrich the log entry with hostname, location, and network details. Only collect and look up IP addresses with proper authorization and in compliance with privacy and data-protection laws.

## Features

- **Location & Network Fields:** Displays `ip`, `hostname`, `city`, `region`, `country`, `loc` (longitude and latitude), `org`, `postal`, and `timezone`.
- **Console Styling:** Uses `pystyle` for terminal formatting and `shutil` for console/terminal handling.
- **IP Logger Integration:** Built to pair with the Discord IP logger workflow for richer log output.

## Output Fields

| Field | Description | Example |

| `ip` | Target IPv4 or IPv6 address | `8.8.8.8` |

| `hostname` | Reverse DNS hostname (if available) | `dns.google` |

| `city` | City name | `Mountain View` |

| `region` | State, district, or region | `California` |

| `country` | Country code or name | `US` |

| `loc` | Latitude and longitude coordinates | `37.3860,-122.0838` |

| `org` | Autonomous System Number (ASN) / organization | `AS15169 Google LLC` |

| `postal` | Postal or ZIP code | `94043` |

| `timezone` | Timezone identifier | `America/Los_Angeles` |

## Requirements

- **Python 3.x**
- **Standard library modules:** `shutil`, `typing`
- **External packages:** `requests`, `pystyle`

## Setup & Usage

1. **Install external dependencies:**

`pip install requests pystyle`

2. **Run the geolocator:**

`python [geolocator_script.py]`
