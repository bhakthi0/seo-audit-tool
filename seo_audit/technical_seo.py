import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse

def check_technical_seo(url, html_content):
    """
    Analyzes Robots.txt, Sitemap.xml, and Schema Markup without touching auditor.py
    """
    parsed_url = urlparse(url)
    base_url = f"{parsed_url.scheme}://{parsed_url.netloc}"
    
    tech_results = {
        "robots_txt": {"status": "Poor", "message": "Missing robots.txt file."},
        "sitemap_xml": {"status": "Poor", "message": "Missing sitemap.xml file."},
        "schema_markup": {"status": "Poor", "message": "No structured data (Schema JSON-LD) found."}
    }
    
    headers = {"User-Agent": "Mozilla/5.0"}
    
    # 1. Check Robots.txt
    try:
        robots_url = f"{base_url}/robots.txt"
        robots_res = requests.get(robots_url, headers=headers, timeout=5)
        if robots_res.status_code == 200:
            tech_results["robots_txt"] = {"status": "Good", "message": f"Found robots.txt at {robots_url}"}
    except Exception:
        pass

    # 2. Check Sitemap.xml
    try:
        sitemap_url = f"{base_url}/sitemap.xml"
        sitemap_res = requests.get(sitemap_url, headers=headers, timeout=5)
        if sitemap_res.status_code == 200:
            tech_results["sitemap_xml"] = {"status": "Good", "message": f"Found sitemap.xml at {sitemap_url}"}
    except Exception:
        pass

    # 3. Check Schema Markup
    soup = BeautifulSoup(html_content, "html.parser")
    schema_tags = soup.find_all("script", type="application/ld+json")
    if schema_tags:
        tech_results["schema_markup"] = {
            "status": "Good",
            "message": f"Found {len(schema_tags)} Schema structured data block(s)."
        }
        
    return tech_results