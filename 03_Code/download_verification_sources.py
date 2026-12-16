
from pathlib import Path
import requests

BASE = Path(__file__).resolve().parents[1]

sources = {
    "netflix": {
        "netflix_ads_faq.html":
            "https://advertising.netflix.com/en-us/faqs",

        "netflix_programmatic.html":
            "https://about.netflix.com/en/news/amazon-ads-netflix-partner-offer-programmatic-buying-on-netflix-ads-plan",

        "netflix_india_availability.html":
            "https://www.telegraphindia.com/entertainment/netflix-plans-to-expand-ads-plan-to-15-new-countries-in-2027-india-not-on-list/cid/2160502",
    },

    "whatsapp": {
        "whatsapp_ads_policy.html":
            "https://business.whatsapp.com/whatsapp-ads/policy",

        "meta_ads.html":
            "https://www.facebook.com/business/ads",
    },

    "jiohotstar": {
        "jiohotstar_ads.html":
            "https://ads.hotstar.com/",

        "jiohotstar_cost_coverage.html":
            "https://www.j91e.in/blog/jio-hotstar-ads-cost-2026",
    }
}

headers = {
    "User-Agent": "Mozilla/5.0 (compatible; research/1.0)"
}

for publisher, files in sources.items():

    output_dir = (
        BASE / "02_Verification" / "evidence" / publisher
    )

    output_dir.mkdir(parents=True, exist_ok=True)

    for filename, url in files.items():

        try:
            response = requests.get(
                url,
                headers=headers,
                timeout=30
            )

            response.raise_for_status()

            destination = output_dir / filename

            destination.write_bytes(response.content)

            print("SAVED:", destination)
            print("HTTP:", response.status_code)

        except requests.RequestException as error:

            print("FAILED:", url)
            print("Reason:", error)
