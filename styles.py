GLOBAL_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');

/* ── RESET & BASE ── */
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html, body, [data-testid="stAppViewContainer"], [data-testid="stApp"] {
    font-family: 'Inter', sans-serif !important;
    background: #F5F7FA !important;
    color: #1A1A2E !important;
}

/* Hide Streamlit chrome */
#MainMenu, header[data-testid="stHeader"], footer,
[data-testid="stToolbar"], [data-testid="stDecoration"],
[data-testid="collapsedControl"] { display: none !important; }

/* ── SIDEBAR ── */
[data-testid="stSidebar"] {
    background: #FFFFFF !important;
    border-right: 1px solid #F0F0F5 !important;
    min-width: 220px !important;
    max-width: 220px !important;
    box-shadow: 4px 0 20px rgba(0,0,0,0.04) !important;
}
[data-testid="stSidebar"] > div:first-child { padding: 0 !important; }
[data-testid="stSidebarContent"] { padding: 0 !important; }

/* Remove default sidebar padding */
section[data-testid="stSidebar"] .block-container { padding: 0 !important; }

/* Sidebar nav links */
[data-testid="stSidebar"] a {
    text-decoration: none !important;
    color: #6B7280 !important;
}

/* ── MAIN CONTENT ── */
.main .block-container {
    padding: 0 !important;
    max-width: 100% !important;
}
[data-testid="stMainBlockContainer"] {
    padding: 0 !important;
    max-width: 100% !important;
}

/* ── SCROLLBAR ── */
::-webkit-scrollbar { width: 6px; height: 6px; }
::-webkit-scrollbar-track { background: #F5F7FA; }
::-webkit-scrollbar-thumb { background: #D1D5DB; border-radius: 10px; }
::-webkit-scrollbar-thumb:hover { background: #9CA3AF; }

/* ── BUTTONS ── */
.stButton > button {
    background: linear-gradient(135deg, #E53935, #C62828) !important;
    color: white !important;
    border: none !important;
    border-radius: 50px !important;
    padding: 10px 24px !important;
    font-family: 'Inter', sans-serif !important;
    font-weight: 600 !important;
    font-size: 14px !important;
    cursor: pointer !important;
    transition: all 0.2s ease !important;
    box-shadow: 0 4px 15px rgba(229,57,53,0.3) !important;
}
.stButton > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 20px rgba(229,57,53,0.4) !important;
}

/* ── SELECTBOX ── */
.stSelectbox > div > div {
    border-radius: 12px !important;
    border: 1.5px solid #E5E7EB !important;
    font-family: 'Inter', sans-serif !important;
    background: #FFFFFF !important;
}

/* ── SLIDER ── */
.stSlider [data-baseweb="slider"] > div:first-child { background: #F3F4F6 !important; }
.stSlider [data-baseweb="slider"] [data-testid="stThumbValue"] { display: none !important; }

/* ── TEXT INPUT ── */
.stTextInput > div > div > input {
    border-radius: 12px !important;
    border: 1.5px solid #E5E7EB !important;
    font-family: 'Inter', sans-serif !important;
    background: #FFFFFF !important;
    padding: 12px 16px !important;
}

/* ── HIDE STREAMLIT ELEMENTS ── */
.css-1dp5vir, .css-fg4pbf { display: none !important; }
div[class*="ViewerBadge"] { display: none !important; }
.stDeployButton { display: none !important; }

/* ── UTILITY CLASSES ── */
.hc-card {
    background: #FFFFFF;
    border-radius: 20px;
    padding: 24px;
    box-shadow: 0 4px 20px rgba(0,0,0,0.05);
    border: 1px solid rgba(0,0,0,0.04);
}

.hc-tag {
    display: inline-block;
    padding: 4px 10px;
    border-radius: 20px;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 0.5px;
    text-transform: uppercase;
}
.tag-red { background: #E53935; color: white; }
.tag-green { background: #22C55E; color: white; }
.tag-blue { background: #3B82F6; color: white; }
.tag-orange { background: #F97316; color: white; }
.tag-purple { background: #8B5CF6; color: white; }

.hc-btn-primary {
    display: inline-block;
    background: linear-gradient(135deg, #E53935, #C62828);
    color: white !important;
    padding: 10px 22px;
    border-radius: 50px;
    font-weight: 600;
    font-size: 13px;
    text-decoration: none;
    box-shadow: 0 4px 15px rgba(229,57,53,0.3);
    cursor: pointer;
    border: none;
    transition: all 0.2s;
}
.hc-btn-secondary {
    display: inline-block;
    background: rgba(255,255,255,0.15);
    color: white !important;
    padding: 10px 22px;
    border-radius: 50px;
    font-weight: 600;
    font-size: 13px;
    text-decoration: none;
    border: 1.5px solid rgba(255,255,255,0.4);
    cursor: pointer;
    transition: all 0.2s;
}

.hc-stat-label {
    font-size: 11px;
    font-weight: 600;
    color: #9CA3AF;
    text-transform: uppercase;
    letter-spacing: 0.6px;
    margin-bottom: 4px;
}
.hc-stat-value {
    font-size: 28px;
    font-weight: 800;
    color: #111827;
    line-height: 1;
}
.hc-stat-unit {
    font-size: 12px;
    font-weight: 600;
    color: #6B7280;
    margin-left: 2px;
}

.status-badge-red {
    background: #FEF2F2;
    color: #E53935;
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: 700;
    display: inline-block;
}
.status-badge-green {
    background: #F0FDF4;
    color: #22C55E;
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: 700;
    display: inline-block;
}
.status-badge-orange {
    background: #FFF7ED;
    color: #F97316;
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: 700;
    display: inline-block;
}
</style>
"""

SIDEBAR_CSS = """
<style>
.sidebar-wrapper {
    padding: 0;
    height: 100vh;
    display: flex;
    flex-direction: column;
}
.sidebar-logo {
    padding: 28px 24px 20px;
    border-bottom: 1px solid #F3F4F6;
}
.sidebar-logo .brand-name {
    font-size: 18px;
    font-weight: 800;
    color: #E53935;
    letter-spacing: -0.3px;
    line-height: 1;
}
.sidebar-logo .brand-sub {
    font-size: 9px;
    font-weight: 600;
    color: #9CA3AF;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    margin-top: 3px;
}
.sidebar-nav {
    padding: 16px 12px;
    flex: 1;
}
.nav-item {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 11px 14px;
    border-radius: 12px;
    font-size: 14px;
    font-weight: 500;
    color: #6B7280;
    cursor: pointer;
    transition: all 0.15s ease;
    margin-bottom: 2px;
    text-decoration: none;
}
.nav-item:hover {
    background: #FEF2F2;
    color: #E53935;
}
.nav-item.active {
    background: #FEF2F2;
    color: #E53935;
    font-weight: 600;
    position: relative;
}
.nav-item.active::before {
    content: '';
    position: absolute;
    left: 0;
    top: 50%;
    transform: translateY(-50%);
    width: 3px;
    height: 60%;
    background: #E53935;
    border-radius: 0 4px 4px 0;
}
.nav-icon { font-size: 16px; opacity: 0.8; }
.sidebar-bottom {
    padding: 16px 12px;
    border-top: 1px solid #F3F4F6;
}
.sidebar-user {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 10px 14px;
    border-radius: 12px;
    background: #F9FAFB;
}
.user-avatar {
    width: 34px; height: 34px;
    border-radius: 50%;
    background: linear-gradient(135deg, #E53935, #C62828);
    display: flex; align-items: center; justify-content: center;
    font-size: 13px; font-weight: 700; color: white;
    flex-shrink: 0;
}
.user-name { font-size: 13px; font-weight: 600; color: #111827; }
.user-role { font-size: 11px; color: #9CA3AF; }
</style>
"""