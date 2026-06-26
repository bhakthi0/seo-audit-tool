import requests

def check_performance(url):
    """
    Calls the free, public Google PageSpeed Insights API to fetch 
    Core Web Vitals and performance scores.
    """
    api_url = "https://www.googleapis.com/pagespeedonline/v5/runPagespeed"
    
    params = {
        "url": url,
        "category": "performance",
        "strategy": "desktop" 
    }
    
    perf_results = {
        "performance_score": {"score": 0, "status": "Poor"},
        "FCP": {"value": "N/A", "status": "Poor"},
        "LCP": {"value": "N/A", "status": "Poor"},
        "CLS": {"value": "N/A", "status": "Good"},
        "TTFB": {"value": "N/A", "status": "Poor"}
    }
    
    try:
        # Note: Google takes about 10-15 seconds to run the test
        response = requests.get(api_url, params=params, timeout=30)
        if response.status_code != 200:
            return perf_results
            
        data = response.json()
        raw_score = data.get("lighthouseResult", {}).get("categories", {}).get("performance", {}).get("score", 0)
        score_100 = int(raw_score * 100)
        
        status = "Good" if score_100 >= 90 else ("Needs Improvement" if score_100 >= 50 else "Poor")
        perf_results["performance_score"] = {"score": score_100, "status": status}
        
        audits = data.get("lighthouseResult", {}).get("audits", {})
        metrics_map = {
            "first-contentful-paint": "FCP",
            "largest-contentful-paint": "LCP",
            "cumulative-layout-shift": "CLS",
            "time-to-first-byte": "TTFB"
        }
        
        for api_key, dict_key in metrics_map.items():
            audit_data = audits.get(api_key, {})
            display_value = audit_data.get("displayValue", "N/A")
            score = audit_data.get("score", 0)
            metric_status = "Good" if score >= 0.9 else ("Needs Improvement" if score >= 0.5 else "Poor")
            
            perf_results[dict_key] = {"value": display_value, "status": metric_status}
            
        return perf_results
    except Exception:
        return perf_results