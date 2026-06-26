from bs4 import BeautifulSoup

def check_accessibility(html_content):
    """
    Analyzes core accessibility features: HTML Lang, Heading Hierarchy, and Form Labels.
    """
    soup = BeautifulSoup(html_content, "html.parser")
    
    access_results = {
        "language_attribute": {"status": "Poor", "message": "Missing <html lang='...'> attribute."},
        "heading_hierarchy": {"status": "Good", "message": "Heading structure looks logical."},
        "form_labels": {"status": "Good", "message": "All explicit input forms have descriptive labels."}
    }
    
    # 1. Check Language Attribute
    html_tag = soup.find("html")
    if html_tag and html_tag.get("lang"):
        access_results["language_attribute"] = {
            "status": "Good",
            "message": f"Language attribute specified: lang='{html_tag.get('lang')}'"
        }
        
    # 2. Check Heading Hierarchy (e.g., catching if an H3 shows up before an H2)
    headings = soup.find_all(["h1", "h2", "h3", "h4", "h5", "h6"])
    highest_seen = 0
    for h in headings:
        current_level = int(h.name[1]) # Extracts the '2' out of 'h2'
        if current_level > highest_seen + 1 and highest_seen != 0:
            access_results["heading_hierarchy"] = {
                "status": "Needs Improvement",
                "message": f"Heading structure skips levels (found {h.name} out of order)."
            }
            break
        highest_seen = max(highest_seen, current_level)

    # 3. Check Form Labels
    inputs = soup.find_all("input", type=["text", "email", "password", "search"])
    missing_labels = 0
    for inp in inputs:
        inp_id = inp.get("id")
        # Check if an explicit <label for="id"> matches this input
        if inp_id:
            label = soup.find("label", attrs={"for": inp_id})
            if not label:
                missing_labels += 1
        else:
            missing_labels += 1
            
    if missing_labels > 0:
        access_results["form_labels"] = {
            "status": "Needs Improvement",
            "message": f"Found {missing_labels} form input fields missing descriptive labels."
        }

    return access_results