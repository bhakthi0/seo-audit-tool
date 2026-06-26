def generate_recommendations(tech_data, access_data, perf_data):
    """
    Analyzes the audit data and generates concrete action items 
    and code-fix suggestions for the user.
    """
    suggestions = []
    
    # 1. Technical SEO Recommendations
    if tech_data.get("robots_txt", {}).get("status") != "Good":
        suggestions.append({
            "category": "Technical SEO",
            "issue": "Missing or Invalid Robots.txt",
            "fix": "Create a `robots.txt` file in your website's root directory to instruct search engine bots how to crawl your site.",
            "snippet": "User-agent: *\nAllow: /"
        })
        
    if tech_data.get("sitemap_xml", {}).get("status") != "Good":
        suggestions.append({
            "category": "Technical SEO",
            "issue": "Missing XML Sitemap",
            "fix": "Generate an XML sitemap listing all your important pages and submit it via Google Search Console.",
            "snippet": "\n<urlset xmlns='http://www.sitemaps.org/schemas/sitemap/0.9'>\n  <url><loc>https://your-site.com/</loc></url>\n</urlset>"
        })
        
    if tech_data.get("schema_markup", {}).get("status") != "Good":
        suggestions.append({
            "category": "Technical SEO",
            "issue": "Missing Schema Markup (Structured Data)",
            "fix": "Add JSON-LD schema markup to your HTML head to help Google understand your content context (e.g., Organization, Article, or Product schema).",
            "snippet": "<script type=\"application/ld+json\">\n{\n  \"@context\": \"https://schema.org\",\n  \"@type\": \"Organization\",\n  \"name\": \"Your Brand\"\n}\n</script>"
        })

    # 2. Accessibility Recommendations
    if access_data.get("language_attribute", {}).get("status") != "Good":
        suggestions.append({
            "category": "Accessibility",
            "issue": "Missing HTML Language Attribute",
            "fix": "Add the `lang` attribute to your opening `<html>` tag so screen readers know what language to read aloud.",
            "snippet": "<html lang=\"en\">"
        })
        
    if access_data.get("heading_hierarchy", {}).get("status") != "Good":
        suggestions.append({
            "category": "Accessibility",
            "issue": "Skipped or Broken Heading Hierarchy",
            "fix": "Restructure your headings chronologically. Do not skip header levels (e.g., nesting an <h3> directly inside an <h1> without an <h2>).",
            "snippet": "<h1>Main Page Title</h1>\n  <h2>Section Heading</h2>\n    <h3>Sub-section Detail</h3>"
        })
        
    if access_data.get("form_labels", {}).get("status") != "Good":
        suggestions.append({
            "category": "Accessibility",
            "issue": "Missing Form Input Labels",
            "fix": "Ensure all text input fields have a matching `<label>` element with a corresponding `for` attribute matching the input's `id`.",
            "snippet": "<label for=\"email_field\">Email Address:</label>\n<input type=\"email\" id=\"email_field\">"
        })

    # 3. Performance / Core Web Vitals Recommendations
    perf_score = perf_data.get("performance_score", {}).get("score", 100) if "error" not in perf_data else 100
    if perf_score < 90:
        suggestions.append({
            "category": "Performance SEO",
            "issue": f"Low Core Web Vitals Score ({perf_score}/100)",
            "fix": "Optimize your performance metrics (LCP, CLS, FCP) by deferring non-essential JavaScript, leveraging modern image formats (WebP), and ensuring text remains visible during webfont loads.",
            "snippet": "/* Add to CSS to prevent font layout shifts (CLS) */\n@font-face {\n  font-display: swap;\n}"
        })

    return suggestions