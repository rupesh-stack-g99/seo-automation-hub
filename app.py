import streamlit as st

# 1. Page Configuration
st.set_page_config(
    page_title="Growth99 Audit Tools",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. Premium CSS
st.markdown("""
<style>
.block-container {
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}

.tool-card {
    background: rgba(128, 128, 128, 0.05);
    backdrop-filter: blur(10px);
    -webkit-backdrop-filter: blur(10px);
    border: 1px solid rgba(128, 128, 128, 0.18);
    border-radius: 16px;
    padding: 30px;
    margin-bottom: 15px;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.03);
    transition: all 0.4s cubic-bezier(0.16, 1, 0.3, 1);
    min-height: 220px;
}

.tool-card:hover {
    transform: translateY(-6px);
    border-color: rgba(37, 99, 235, 0.4);
    box-shadow: 0 15px 35px rgba(37, 99, 235, 0.08);
    background: rgba(128, 128, 128, 0.08);
}

.tool-title {
    color: var(--text-color);
    font-size: 23px;
    font-weight: 700;
    letter-spacing: -0.5px;
    margin-bottom: 12px;
    display: flex;
    align-items: center;
    gap: 12px;
}

.tool-desc {
    color: var(--text-color);
    opacity: 0.78;
    font-size: 15px;
    line-height: 1.6;
}
</style>
""", unsafe_allow_html=True)


# 3. Dashboard Heading
st.markdown("# ⚡ Growth99 Audit Tools")

st.write("")
st.divider()


# 4. Audit Tools - First Row
col1, col2, col3 = st.columns(3, gap="large")


# IMAGE ALT CHECKER
with col1:
    st.markdown("""
        <div class="tool-card">
            <div class="tool-title">🖼️ Image Alt Checker</div>
            <div class="tool-desc">
                Analyze website images to identify missing or empty ALT
                attributes. Improve image accessibility, image SEO,
                and search engine understanding of visual content.
            </div>
        </div>
    """, unsafe_allow_html=True)

    st.link_button(
        "Check Image Alt Tags ↗️",
        "https://image-alt-tag-checker-g99.streamlit.app/",
        use_container_width=True,
        type="primary"
    )


# SCHEMA CHECKER
with col2:
    st.markdown("""
        <div class="tool-card">
            <div class="tool-title">🔍 Schema Checker</div>
            <div class="tool-desc">
                Validate website structured data and schema markup.
                Identify implementation issues and improve structured
                data quality for search engine understanding.
            </div>
        </div>
    """, unsafe_allow_html=True)

    st.link_button(
        "Validate Schema ↗️",
        "https://schema-checker-growth99.streamlit.app/",
        use_container_width=True,
        type="primary"
    )


# SEO VITAL AUDIT
with col3:
    st.markdown("""
        <div class="tool-card">
            <div class="tool-title">🚀 SEO Vital Audit</div>
            <div class="tool-desc">
                Perform a comprehensive SEO health audit to identify
                technical issues, optimization opportunities, and
                areas affecting overall website SEO performance.
            </div>
        </div>
    """, unsafe_allow_html=True)

    st.link_button(
        "Run SEO Vital Audit ↗️",
        "https://page-speed-auditor-growth99.streamlit.app/",
        use_container_width=True,
        type="primary"
    )


# 5. Audit Tools - Second Row
st.write("")
col4, col5, col6 = st.columns(3, gap="large")


# CATEGORY & TAG NOINDEX CHECKER
with col4:
    st.markdown("""
        <div class="tool-card">
            <div class="tool-title">🚫 Category & Tag Noindex Checker</div>
            <div class="tool-desc">
                Check category and tag archive pages for noindex
                directives. Identify indexing issues and verify
                whether these pages are configured correctly
                for search engine crawling and indexing.
            </div>
        </div>
    """, unsafe_allow_html=True)

    st.link_button(
        "Check Category & Tag Noindex ↗️",
        "https://category-tag-noindex-checker-g99.streamlit.app/",
        use_container_width=True,
        type="primary"
    )


# SITEMAP AUDITOR
with col5:
    st.markdown("""
        <div class="tool-card">
            <div class="tool-title">🗺️ Sitemap Auditor</div>
            <div class="tool-desc">
                Audit sitemaps to identify broken URLs,
                duplicate URLs, and sitemap-related issues.
                Improve sitemap accuracy and ensure search engines
                can discover valid website pages.
            </div>
        </div>
    """, unsafe_allow_html=True)

    st.link_button(
        "Run Sitemap Audit ↗️",
        "https://sitemap-auditor-g99.streamlit.app/",
        use_container_width=True,
        type="primary"
    )


# OPEN GRAPH CHECKER
with col6:
    st.markdown("""
        <div class="tool-card">
            <div class="tool-title">🌐 Open Graph Checker</div>
            <div class="tool-desc">
                Analyze Open Graph meta tags to identify missing
                or incorrect social sharing metadata. Verify OG titles,
                descriptions, images, and URLs to improve link previews
                across social media platforms.
            </div>
        </div>
    """, unsafe_allow_html=True)

    st.link_button(
        "Check Open Graph Tags ↗️",
        "https://og-checker-g99.streamlit.app/",
        use_container_width=True,
        type="primary"
    )


# 6. Footer
st.write("")
st.divider()

footer_left, footer_right = st.columns(2)

with footer_left:
    st.caption(
        "© 2026 Growth99 Automation Systems. All rights reserved."
    )

with footer_right:
    st.markdown(
        "<p style='text-align: right; color: gray; "
        "font-size: 0.8rem; opacity: 0.4;'>"
        "v5.5 // Growth99 Audit Tools</p>",
        unsafe_allow_html=True
    )
