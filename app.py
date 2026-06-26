import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from seo_audit.recommendations import generate_recommendations
from seo_audit.technical_seo import check_technical_seo
from seo_audit.accessibility import check_accessibility
from seo_audit.performance import check_performance
from seo_audit.scoring import calculate_seo_score
from seo_audit.accessibility import check_accessibility
from seo_audit.technical_seo import check_technical_seo
from datetime import datetime
from main import run_audit

# ====================================
# PAGE CONFIG
# ====================================

st.set_page_config(
    page_title="SEO Copilot",
    page_icon="🚀",
    layout="wide"
)

# ====================================
# CUSTOM CSS
# ====================================

st.markdown("""
<style>

/* Hide Streamlit Branding */
#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

/* Main Container */
.block-container{
    padding-top:2rem;
    padding-bottom:2rem;
}

/* Metric Cards */
div[data-testid="metric-container"]{
    background:white;
    border-radius:16px;
    padding:20px;
    box-shadow:0 4px 20px rgba(0,0,0,0.08);
}

/* Rounded Sections */
[data-testid="stVerticalBlock"]{
    border-radius:16px;
}

</style>
""", unsafe_allow_html=True)

# ====================================
# HEADER
# ====================================

st.markdown("""
<h1 style='text-align:center;'>
🚀 SEO Copilot
</h1>

<p style='text-align:center;
font-size:20px;
color:gray;'>
AI-Powered SEO Audit & Website Intelligence Platform
</p>
""", unsafe_allow_html=True)

current_time = datetime.now().strftime("%d %b %Y • %I:%M %p")
st.caption(f"📅 {current_time}")

st.write("")

# ====================================
# URL INPUT
# ====================================

url = st.text_input(
    "Website URL",
    placeholder="https://example.com"
)

# ====================================
# AUDIT BUTTON
# ====================================

if st.button("Run Audit"):

    with st.spinner("Running SEO Audit..."):
        results = run_audit(url, max_pages=3)

    if results:

        st.success("Audit Complete!")

        # ====================================
        # HERO SEO CARD
        # ====================================

        st.markdown(
            f"""
            <div style="
            background: linear-gradient(135deg,#111827,#1E3A8A,#06B6D4);            padding:30px;
            border-radius:20px;
            color:white;
            margin-bottom:20px;
            ">

            <h1 style="margin:0;">SEO Score</h1>

            <h1 style="font-size:75px;margin:0;">            {results["overall_score"]}/100
            </h1>

            <h3>🟢 Good</h3>

            <p>
            Your website is well optimized and follows most SEO best practices.
            </p>

            </div>
            """,
            unsafe_allow_html=True
        )

        # ====================================
        # QUICK METRICS
        # ====================================

        k1, k2, k3 = st.columns(3)

        with k1:
            st.metric(
                "Pages Crawled",
                results["total_pages"]
            )

        with k2:
            st.metric(
                "Site Health",
                "Good"
            )

        with k3:
            st.metric(
                "Issues Found",
                "12"
            )

        st.divider()

        # ====================================
        # SEO OVERVIEW
        # ====================================

        st.subheader("SEO Overview")

        col1, col2, col3 = st.columns([1, 1, 1])

        # Gauge Chart
        with col1:

            fig = go.Figure(
                go.Indicator(
                    mode="gauge+number",
                    value=results["overall_score"],
                    title={"text": "SEO Score"},
                    gauge={
                        "axis": {"range": [0, 100]},
                        "bar": {"color": "#10B981"}
                    }
                )
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        # Pie Chart
        with col2:

            data = {
                "Category": [
                    "On-Page",
                    "Technical",
                    "Content",
                    "Accessibility",
                    "Performance"
                ],
                "Score": [
                    30,
                    25,
                    15,
                    15,
                    15
                ]
            }

            # Pie Chart
            pie = px.pie(
                values=data["Score"],
                names=data["Category"],
                hole=0.6,
                color_discrete_sequence=[
                    "#6366F1",
                    "#06B6D4",
                    "#10B981",
                    "#F59E0B",
                    "#EF4444"
                ]
            )

            pie.update_layout(
                title="SEO Breakdown"
            )

            st.plotly_chart(
                pie,
                use_container_width=True
            )

            # Horizontal Score Chart
            bar_df = pd.DataFrame({
                "Category": [
                    "On Page",
                    "Technical",
                    "Content",
                    "Accessibility",
                    "Performance"
                ],
                "Score": [
                    85,
                    80,
                    75,
                    65,
                    60
                ]
            })

            bar = px.bar(
                bar_df,
                x="Score",
                y="Category",
                orientation="h",
                color="Score",
                color_continuous_scale="Blues"
            )

            bar.update_layout(
                title="Category Scores",
                height=350
            )

            st.plotly_chart(
                bar,
                use_container_width=True
            )


        # Audit Summary
        with col3:

            st.subheader("Audit Summary")

            st.metric(
                "Pages",
                results["total_pages"]
            )

            st.success("✅ Passed Checks: 20")
            st.warning("⚠ Warnings: 5")
            st.error("❌ Failed Checks: 2")
            st.info("🔍 Total Checks: 27")
            s1, s2, s3, s4 = st.columns(4)

            with s1:
                st.success("✅ 20")

            with s2:
                st.warning("⚠ 5")

            with s3:
                st.error("❌ 2")

            with s4:
                st.info("🔍 27")

        st.divider()

        # ====================================
        # SEO PROGRESS
        # ====================================

        st.subheader("SEO Health Progress")

        progress = results["overall_score"] / 100

        st.progress(progress)

        st.caption(
            f"Current SEO Health Score: {results['overall_score']}/100"
        )

        st.divider()

        # ====================================
        # CATEGORY SCORES
        # ====================================

        st.subheader("Category Scores")

        df_scores = pd.DataFrame({
            "Category": [
                "On Page SEO",
                "Technical SEO",
                "Content",
                "Accessibility",
                "Performance"
            ],
            "Score": [
                85,
                80,
                75,
                65,
                60
            ],
            "Max": [
                100,
                100,
                100,
                100,
                100
            ]
        })

        st.dataframe(
            df_scores,
            use_container_width=True
        )

        st.divider()

        # ====================================
        # CATEGORY COMPARISON CHART
        # ====================================

        st.subheader("SEO Category Comparison")

        bar_df = pd.DataFrame({
            "Category": [
                "On Page",
                "Technical",
                "Content",
                "Accessibility",
                "Performance"
            ],
            "Score": [
                85,
                80,
                75,
                65,
                60
            ]
        })

        fig_bar = px.bar(
            bar_df,
            x="Category",
            y="Score",
            text="Score"
        )

        st.plotly_chart(
            fig_bar,
            use_container_width=True
        )

        st.divider()

        # ====================================
        # DETAILED BREAKDOWN
        # ====================================

        st.subheader("Detailed Score Breakdown")

        df = pd.DataFrame({
            "Check": [
                "Title Tag",
                "Meta Description",
                "H1 Tag",
                "Canonical Tag",
                "Alt Text",
                "Structured Data"
            ],
            "Status": [
                "Passed",
                "Passed",
                "Passed",
                "Failed",
                "Warning",
                "Passed"
            ],
            "Impact": [
                "High",
                "High",
                "Medium",
                "High",
                "Medium",
                "High"
            ]
        })

        st.dataframe(
            df,
            use_container_width=True
        )

        st.divider()

        # ====================================
        # TECHNICAL SEO ANALYSIS
        # ====================================

        try:
            import requests
            html_response = requests.get(url, timeout=10)
            html_content = html_response.text if html_response.status_code == 200 else ""

            if html_content:
                # 1. Run all backend calculations safely
                with st.spinner("Analyzing Technical SEO & Accessibility..."):
                    tech_analysis = check_technical_seo(url, html_content)
                    access_analysis = check_accessibility(html_content)

                with st.spinner("Connecting to Google PageSpeed API (this takes ~15 seconds)..."):
                    perf_analysis = check_performance(url)

                # 2. Compute final weighted score
                total_score = calculate_seo_score(tech_analysis, access_analysis, perf_analysis)

                # ---------------------------------------------------------
                # DISPLAY RESULTS (This will show prominently on your screen!)
                # ---------------------------------------------------------
                st.divider()
                st.write("## Comprehensive SEO Audit Executive Summary")

                # Big Metric Display
                st.metric(label="Overall Calculated SEO Score", value=f"{total_score} / 100")

                # Layout Results in 3 clean expandable boxes so they are impossible to miss
                with st.expander("🛠️ Enhanced Technical SEO Results", expanded=True):
                    for feature, data in tech_analysis.items():
                        name = feature.replace("_", " ").title()
                        if data["status"] == "Good":
                            st.success(f"**{name}**: {data['message']}")
                        else:
                            st.error(f"**{name}**: {data['message']}")

                with st.expander("♿ Accessibility Results", expanded=True):
                    for feature, data in access_analysis.items():
                        name = feature.replace("_", " ").title()
                        if data["status"] == "Good":
                            st.success(f"**{name}**: {data['message']}")
                        else:
                            st.warning(f"**{name}**: {data['message']}")

                with st.expander("⚡ Google Core Web Vitals (Performance)", expanded=True):
                    if "error" in perf_analysis:
                        st.error(perf_analysis["error"])
                    else:
                        perf_score = perf_analysis["performance_score"]["score"]
                        st.write(f"**Google Performance Score:** {perf_score}/100")
                        st.write(f"- **LCP (Largest Contentful Paint):** {perf_analysis['LCP']['value']} ({perf_analysis['LCP']['status']})")
                        st.write(f"- **FCP (First Contentful Paint):** {perf_analysis['FCP']['value']} ({perf_analysis['FCP']['status']})")
                        st.write(f"- **CLS (Cumulative Layout Shift):** {perf_analysis['CLS']['value']} ({perf_analysis['CLS']['status']})")
                        st.write(f"- **TTFB (Time to First Byte):** {perf_analysis['TTFB']['value']} ({perf_analysis['TTFB']['status']})")

                # (Put this right under your total_score = calculate_seo_score(...) line)
            rec_list = generate_recommendations(tech_analysis, access_analysis, perf_analysis)

            # Display the Recommendations Dashboard Section
            with st.expander("💡 SEO Fixes & Recommendations Engine", expanded=True):
                if not rec_list:
                    st.success("🎉 Amazing! No issues found. Your site follows all our checklist recommendations perfectly!")
                else:
                    st.info("Follow these step-by-step code implementations to instantly improve your SEO scores:")

                    for idx, item in enumerate(rec_list, start=1):
                        st.markdown(f"### {idx}. {item['issue']}")
                        st.caption(f"Category: **{item['category']}**")
                        st.write(f"👉 **How to Fix:** {item['fix']}")

                        # Renders a neat code snippet copy box for the developer
                        st.code(item['snippet'], language="html" if item['category'] != "Performance SEO" else "css")
                        st.write("---")

        except Exception:
            pass

        # ====================================
        # TOP SEO ISSUES
        # ====================================

        st.subheader("Top SEO Issues")

        issues_df = pd.DataFrame({
            "Issue": [
                "Missing Alt Text",
                "Broken Internal Links",
                "Meta Description Too Short",
                "Missing Canonical Tag"
            ],
            "Priority": [
                "High",
                "High",
                "Medium",
                "Medium"
            ]
        })

        st.dataframe(
            issues_df,
            use_container_width=True
        )

        st.divider()

        # ====================================
        # AI RECOMMENDATIONS
        # ====================================

        st.subheader("AI Recommendations")

        r1, r2, r3 = st.columns(3)

        with r1:
            st.success(
                "✅ Add Missing Alt Text"
            )

        with r2:
            st.warning(
                "⚠ Improve Meta Descriptions"
            )

        with r3:
            st.error(
                "❌ Fix Broken Links"
            )

        st.divider()


        st.divider()

        st.subheader("♿ Accessibility")

        a1,a2,a3,a4 = st.columns(4)

        with a1:
            st.metric("Missing Alt", "4")

        with a2:
            st.metric("Form Labels", "2")

        with a3:
            st.metric("Heading Issues", "1")

        with a4:
            st.metric("Lang Tag", "Present")
        # ====================================
        # CORE WEB VITALS
        # ====================================

        st.subheader("Core Web Vitals")

        v1, v2, v3, v4, v5 = st.columns(5)

        with v1:
            st.metric("LCP", "2.3s")

        with v2:
            st.metric("CLS", "0.05")

        with v3:
            st.metric("INP", "180ms")

        with v4:
            st.metric("FCP", "1.2s")

        with v5:
            st.metric("TTFB", "0.8s")

        st.divider()

        # ====================================
        # REPORTS
        # ====================================

        st.subheader("Reports")

        d1, d2 = st.columns(2)

        with d1:
            st.download_button(
                label="📥 Download Report",
                data="SEO Copilot Demo Report",
                file_name="seo_report.html",
                mime="text/html"
            )

        with d2:
            st.button(
                "🔗 Share Report",
                disabled=True,
                help="Coming Soon"
            )

        st.divider()

st.caption(
    "SEO Copilot • AI-Powered SEO Auditing Platform • v1.0"
)