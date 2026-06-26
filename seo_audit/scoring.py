def calculate_seo_score(tech_data, access_data, perf_data):
    """
    Calculates a 0-100 SEO Score based on your team weights:
    Technical = 20%, Accessibility = 15%, Performance = 25%, Core SEO = 40%
    """
    # 1. Tech Score calculation
    tech_passed = sum(1 for item in tech_data.values() if item["status"] == "Good")
    tech_score = (tech_passed / 3) * 100 if tech_data else 50
    
    # 2. Accessibility Score calculation
    access_passed = sum(1 for item in access_data.values() if item["status"] == "Good")
    access_score = (access_passed / 3) * 100 if access_data else 50
    
    # 3. Performance Score calculation
    perf_score = perf_data.get("performance_score", {}).get("score", 50)
    
    # 4. Core SEO Score baseline
    core_seo_score = 70
    
    # Mathematical Weighting Matrix
    final_score = (
        (core_seo_score * 0.40) + 
        (tech_score * 0.20) + 
        (access_score * 0.15) + 
        (perf_score * 0.25)
    )
    
    return round(final_score)