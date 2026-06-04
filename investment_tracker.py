
from pathlib import Path
from datetime import date
import pandas as pd
import streamlit as st
import plotly.express as px

# =========================
# CONFIG
# =========================
DATA_FILE = Path("investment_data.csv")

APP_USERNAME = "admin"
APP_PASSWORD = "1234"

ACCOUNTS = [
    "Liquid Account - Mama",
    "Liquid Account 2",
    "Wekeza Maisha - Familia"
]

OLD_ACCOUNT_NAMES = {
    "Geza Maisha - Familia": "Wekeza Maisha - Familia",
    "Geza Maisha": "Wekeza Maisha - Familia",
    "Wekeza Maisha": "Wekeza Maisha - Familia",
}

COLUMNS = [
    "date",
    "account",
    "balance",
    "deposit",
    "withdrawal",
    "annual_rate_percent"
]

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="Investment Tracker",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================
# STYLING
# =========================
st.markdown("""
<style>
html, body, [class*="css"]  {
    font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", "Segoe UI", sans-serif;
}

.stApp {
    background:
        radial-gradient(circle at top left, rgba(34, 211, 238, 0.08), transparent 30%),
        radial-gradient(circle at top right, rgba(168, 85, 247, 0.08), transparent 25%),
        linear-gradient(135deg, #050816 0%, #0b1020 50%, #111827 100%);
    color: #ffffff;
}

.block-container {
    max-width: 1750px;
    padding-top: 1.5rem;
    padding-bottom: 2rem;
}

section[data-testid="stSidebar"] {
    background: rgba(10, 14, 26, 0.92);
    border-right: 1px solid rgba(255,255,255,0.08);
}

div[data-testid="stMetric"] {
    background: transparent !important;
    border: none !important;
}

.big-title {
    font-size: 3rem;
    font-weight: 800;
    line-height: 1.1;
    margin-bottom: 0.3rem;
    color: #ffffff;
}

.subtle-text {
    color: #cbd5e1;
    font-size: 1.05rem;
    margin-bottom: 1rem;
}

.glass-card {
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.10);
    border-radius: 24px;
    padding: 1.1rem 1.2rem;
    box-shadow: 0 10px 40px rgba(0,0,0,0.25);
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    margin-bottom: 1rem;
}

.metric-card {
    background: linear-gradient(180deg, rgba(255,255,255,0.08), rgba(255,255,255,0.04));
    border: 1px solid rgba(255,255,255,0.10);
    border-radius: 24px;
    padding: 1rem 1rem 1.1rem 1rem;
    box-shadow: 0 12px 30px rgba(0,0,0,0.20);
    min-height: 150px;
    overflow: visible;
    margin-bottom: 1rem;
}

.metric-title {
    font-size: 0.95rem;
    color: #cbd5e1;
    margin-bottom: 0.45rem;
    font-weight: 600;
}

.metric-value {
    font-size: 2rem;
    font-weight: 800;
    color: #ffffff;
    line-height: 1.15;
    white-space: normal;
    overflow-wrap: anywhere;
    word-break: break-word;
    margin-bottom: 0.45rem;
}

.metric-sub {
    font-size: 0.92rem;
    color: #94a3b8;
}

.metric-green { border-left: 6px solid #22c55e; }
.metric-red { border-left: 6px solid #ef4444; }
.metric-blue { border-left: 6px solid #38bdf8; }
.metric-purple { border-left: 6px solid #a855f7; }
.metric-gold { border-left: 6px solid #f59e0b; }

.menu-card {
    background: linear-gradient(135deg, rgba(30,41,59,0.88), rgba(17,24,39,0.92));
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 28px;
    padding: 1.4rem;
    min-height: 220px;
    box-shadow: 0 12px 40px rgba(0,0,0,0.22);
}

.menu-card h3 {
    margin-top: 0;
    font-size: 1.3rem;
    color: white;
}

.menu-card p {
    color: #cbd5e1;
    font-size: 0.98rem;
    line-height: 1.5;
}

.page-anim-fade {
    animation: fadeIn 0.55s ease;
}
.page-anim-slide {
    animation: slideIn 0.55s ease;
}
.page-anim-zoom {
    animation: zoomIn 0.5s ease;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(8px); }
    to   { opacity: 1; transform: translateY(0); }
}
@keyframes slideIn {
    from { opacity: 0; transform: translateX(20px); }
    to   { opacity: 1; transform: translateX(0); }
}
@keyframes zoomIn {
    from { opacity: 0; transform: scale(0.97); }
    to   { opacity: 1; transform: scale(1); }
}

.login-wrap {
    max-width: 520px;
    margin: 4rem auto;
    padding: 2rem;
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.10);
    border-radius: 28px;
    box-shadow: 0 20px 45px rgba(0,0,0,0.25);
    backdrop-filter: blur(16px);
}

.login-title {
    font-size: 2.3rem;
    font-weight: 800;
    margin-bottom: 0.3rem;
}

.login-sub {
    color: #cbd5e1;
    margin-bottom: 1.5rem;
}

.small-note {
    font-size: 0.88rem;
    color: #94a3b8;
}

hr {
    border: none;
    border-top: 1px solid rgba(255,255,255,0.10);
    margin: 1.4rem 0;
}

/* =========================
   PROFESSIONAL SYSTEM UI OVERRIDE
   ========================= */

.stApp {
    background: linear-gradient(135deg, #0f172a 0%, #111827 45%, #020617 100%) !important;
    color: #e5e7eb !important;
}

.block-container {
    max-width: 1320px !important;
    padding-top: 1.2rem !important;
    padding-left: 2rem !important;
    padding-right: 2rem !important;
}

section[data-testid="stSidebar"] {
    background: #111827 !important;
    border-right: 1px solid rgba(148,163,184,0.20) !important;
}

.big-title {
    font-size: 2.05rem !important;
    font-weight: 700 !important;
    letter-spacing: -0.03em !important;
    color: #f9fafb !important;
    margin-bottom: 0.4rem !important;
}

.subtle-text {
    color: #9ca3af !important;
    font-size: 0.92rem !important;
    line-height: 1.55 !important;
    max-width: 920px !important;
}

.metric-card {
    background: #111827 !important;
    border: 1px solid rgba(148,163,184,0.22) !important;
    border-radius: 16px !important;
    padding: 0.9rem 0.95rem !important;
    min-height: 118px !important;
    box-shadow: 0 8px 22px rgba(0,0,0,0.22) !important;
    overflow: visible !important;
}

.metric-title {
    font-size: 0.78rem !important;
    color: #9ca3af !important;
    font-weight: 600 !important;
    text-transform: uppercase !important;
    letter-spacing: 0.04em !important;
    margin-bottom: 0.45rem !important;
}

.metric-value {
    font-size: 1.35rem !important;
    font-weight: 700 !important;
    color: #f9fafb !important;
    line-height: 1.25 !important;
    white-space: normal !important;
    overflow-wrap: anywhere !important;
    word-break: break-word !important;
}

.metric-sub {
    font-size: 0.76rem !important;
    color: #9ca3af !important;
    margin-top: 0.25rem !important;
}

.glass-card {
    background: #111827 !important;
    border: 1px solid rgba(148,163,184,0.22) !important;
    border-radius: 18px !important;
    padding: 1rem !important;
    box-shadow: 0 8px 22px rgba(0,0,0,0.20) !important;
}

.menu-card {
    background: #111827 !important;
    border: 1px solid rgba(148,163,184,0.22) !important;
    border-radius: 18px !important;
    padding: 1.1rem !important;
    min-height: 170px !important;
    box-shadow: 0 8px 22px rgba(0,0,0,0.20) !important;
}

.menu-card h3 {
    font-size: 1.05rem !important;
    font-weight: 700 !important;
    color: #f9fafb !important;
}

.menu-card p {
    font-size: 0.86rem !important;
    color: #9ca3af !important;
}

.login-wrap {
    max-width: 430px !important;
    margin: 4rem auto !important;
    padding: 1.5rem !important;
    background: #111827 !important;
    border: 1px solid rgba(148,163,184,0.22) !important;
    border-radius: 18px !important;
    box-shadow: 0 10px 30px rgba(0,0,0,0.25) !important;
}

.login-title {
    font-size: 1.55rem !important;
    font-weight: 700 !important;
    letter-spacing: -0.02em !important;
}

.login-sub {
    font-size: 0.86rem !important;
    color: #9ca3af !important;
}

h1, h2, h3 {
    letter-spacing: -0.025em !important;
}

h2 {
    font-size: 1.35rem !important;
}

h3 {
    font-size: 1.05rem !important;
}

div[data-testid="stDataFrame"] {
    border-radius: 14px !important;
    overflow: hidden !important;
}

button {
    border-radius: 10px !important;
    font-weight: 600 !important;
}

</style>
""", unsafe_allow_html=True)

# =========================
# HELPERS
# =========================
def rerun_app():
    try:
        st.rerun()
    except Exception:
        st.experimental_rerun()

def money(x):
    return f"{x:,.2f}"

def signed_money(x):
    if x is None or pd.isna(x):
        return "N/A"
    if x > 0:
        return f"+{x:,.2f}"
    if x < 0:
        return f"-{abs(x):,.2f}"
    return "0.00"

def status_label(x):
    if x is None or pd.isna(x):
        return "Not enough data"
    if x > 0:
        return "Profit"
    if x < 0:
        return "Loss"
    return "No change"

def status_class(x, positive="metric-green", negative="metric-red", neutral="metric-blue"):
    if x is None or pd.isna(x):
        return neutral
    if x > 0:
        return positive
    if x < 0:
        return negative
    return neutral

def render_metric_card(title, value, subtitle="", color_class="metric-blue"):
    st.markdown(
        f"""
        <div class="metric-card {color_class}">
            <div class="metric-title">{title}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-sub">{subtitle}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

def load_data():
    if DATA_FILE.exists():
        df = pd.read_csv(DATA_FILE)

        for col in COLUMNS:
            if col not in df.columns:
                if col in ["date", "account"]:
                    df[col] = ""
                else:
                    df[col] = 0

        df = df[COLUMNS].copy()
        df["account"] = df["account"].replace(OLD_ACCOUNT_NAMES)
        df["date"] = pd.to_datetime(df["date"], errors="coerce")
        df = df.dropna(subset=["date"])

        for col in ["balance", "deposit", "withdrawal", "annual_rate_percent"]:
            df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0.0)

        return df

    empty_df = pd.DataFrame(columns=COLUMNS)
    empty_df["date"] = pd.to_datetime(empty_df["date"], errors="coerce")
    return empty_df


def safe_date_equals(date_series, selected_date):
    dates = pd.to_datetime(date_series, errors="coerce")
    return dates.dt.date == selected_date


def save_data(df):
    df = df.copy()
    df["account"] = df["account"].replace(OLD_ACCOUNT_NAMES)
    df.to_csv(DATA_FILE, index=False)

def get_latest_balances(df):
    if df.empty:
        return pd.DataFrame(columns=["account", "balance", "annual_rate_percent", "date"])

    latest = (
        df.sort_values("date")
        .groupby("account", as_index=False)
        .tail(1)
        [["account", "balance", "annual_rate_percent", "date"]]
        .reset_index(drop=True)
    )
    return latest

def project_balance(start_balance, annual_rate_percent, years, monthly_topup=0, compound_type="daily"):
    rate = annual_rate_percent / 100
    balance = float(start_balance)

    if compound_type == "daily":
        days = int(years * 365)
        daily_rate = rate / 365
        for day in range(1, days + 1):
            balance = balance * (1 + daily_rate)
            if monthly_topup > 0 and day % 30 == 0:
                balance += monthly_topup
    else:
        months = int(years * 12)
        monthly_rate = rate / 12
        for _ in range(months):
            balance = balance * (1 + monthly_rate)
            if monthly_topup > 0:
                balance += monthly_topup

    return balance

def get_snapshot_on_date(df, snapshot_date):
    snap = (
        df[df["date"] == snapshot_date]
        .sort_values(["account", "date"])
        .groupby("account", as_index=False)
        .tail(1)
        .set_index("account")["balance"]
    )
    return snap

def get_reference_date(df, latest_date, period_name):
    unique_dates = sorted(df["date"].dropna().unique())
    if len(unique_dates) < 2:
        return None

    if period_name == "Day":
        prev_dates = [d for d in unique_dates if d < latest_date]
        return max(prev_dates) if prev_dates else None

    if period_name == "Week":
        target = latest_date - pd.Timedelta(days=7)
    elif period_name == "Month":
        target = latest_date - pd.Timedelta(days=30)
    elif period_name == "Year":
        target = latest_date - pd.Timedelta(days=365)
    else:
        return None

    possible = [d for d in unique_dates if d <= target]
    return max(possible) if possible else None

def calculate_profit_loss(df, latest_date, period_name):
    ref_date = get_reference_date(df, latest_date, period_name)
    if ref_date is None:
        return None, None

    latest_snapshot = get_snapshot_on_date(df, latest_date)
    ref_snapshot = get_snapshot_on_date(df, ref_date)

    period_tx = df[(df["date"] > ref_date) & (df["date"] <= latest_date)].copy()

    rows = []
    all_accounts = sorted(set(ACCOUNTS) | set(df["account"].unique()))

    for account in all_accounts:
        current_balance = float(latest_snapshot.get(account, 0.0))
        previous_balance = float(ref_snapshot.get(account, 0.0))

        account_tx = period_tx[period_tx["account"] == account]
        deposits = float(account_tx["deposit"].sum())
        withdrawals = float(account_tx["withdrawal"].sum())

        profit_loss = current_balance - previous_balance - deposits + withdrawals

        rows.append({
            "period": period_name,
            "account": account,
            "from_date": ref_date,
            "to_date": latest_date,
            "previous_balance": previous_balance,
            "current_balance": current_balance,
            "deposits_in_period": deposits,
            "withdrawals_in_period": withdrawals,
            "profit_loss_amount": profit_loss,
            "status": status_label(profit_loss)
        })

    result = pd.DataFrame(rows)
    total_pl = float(result["profit_loss_amount"].sum())
    return total_pl, result

def init_state():
    defaults = {
        "authenticated": False,
        "current_page": "Login",
        "transition_class": "page-anim-fade"
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

def go_to(page_name, transition="page-anim-fade"):
    st.session_state.current_page = page_name
    st.session_state.transition_class = transition
    rerun_app()

# =========================
# INIT
# =========================
init_state()
df = load_data()

# =========================
# LOGIN PAGE
# =========================
def render_login():
    st.markdown('<div class="page-anim-zoom">', unsafe_allow_html=True)
    st.markdown("""
        <div class="login-wrap">
            <div class="login-title">Investment Tracker</div>
            <div class="login-sub">
                Login to access your investment tracking dashboard.
            </div>
    """, unsafe_allow_html=True)

    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Login")

        if submitted:
            if username == APP_USERNAME and password == APP_PASSWORD:
                st.session_state.authenticated = True
                st.session_state.current_page = "Menu"
                st.session_state.transition_class = "page-anim-fade"
                st.success("Login successful")
                rerun_app()
            else:
                st.error("Wrong username or password")

    st.markdown("""
        <div class="small-note">
            Default login: <b>admin</b> / <b>1234</b><br>
            Ukiwa tayari, unaweza kubadilisha hizi credentials ndani ya code.
        </div>
        </div>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# =========================
# SIDEBAR (AUTH ONLY)
# =========================
def render_sidebar(df):
    df = df.copy()
    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    st.sidebar.markdown("## Add Daily Update")
    selected_date = st.sidebar.date_input("Date", value=date.today())
    st.sidebar.info("Ingiza balance ya kila account kwa siku husika.")

    new_entries = []

    for account in ACCOUNTS:
        st.sidebar.markdown(f"### {account}")

        existing_row = df[
            (safe_date_equals(df["date"], selected_date)) &
            (df["account"] == account)
        ]

        previous_latest = df[df["account"] == account].sort_values("date").tail(1)

        default_balance = 0.0
        default_rate = 0.0

        if not existing_row.empty:
            default_balance = float(existing_row.iloc[0]["balance"])
            default_rate = float(existing_row.iloc[0]["annual_rate_percent"])
        elif not previous_latest.empty:
            default_balance = float(previous_latest.iloc[0]["balance"])
            default_rate = float(previous_latest.iloc[0]["annual_rate_percent"])

        balance = st.sidebar.number_input(
            f"Current balance - {account}",
            min_value=0.0,
            value=default_balance,
            step=1000.0,
            format="%.2f",
            key=f"balance_{account}"
        )

        deposit = st.sidebar.number_input(
            f"Deposit today - {account}",
            min_value=0.0,
            value=0.0,
            step=1000.0,
            format="%.2f",
            key=f"deposit_{account}"
        )

        withdrawal = st.sidebar.number_input(
            f"Withdrawal today - {account}",
            min_value=0.0,
            value=0.0,
            step=1000.0,
            format="%.2f",
            key=f"withdrawal_{account}"
        )

        annual_rate = st.sidebar.number_input(
            f"Expected annual return % - {account}",
            min_value=0.0,
            value=default_rate,
            step=0.1,
            format="%.2f",
            key=f"rate_{account}"
        )

        new_entries.append({
            "date": pd.to_datetime(selected_date),
            "account": account,
            "balance": balance,
            "deposit": deposit,
            "withdrawal": withdrawal,
            "annual_rate_percent": annual_rate
        })

    if st.sidebar.button("💾 Save Daily Update", use_container_width=True):
        new_df = pd.DataFrame(new_entries)

        df2 = df[
            ~(
                (safe_date_equals(df["date"], selected_date)) &
                (df["account"].isin(ACCOUNTS))
            )
        ].copy()

        df2 = pd.concat([df2, new_df], ignore_index=True)
        df2 = df2.sort_values(["date", "account"])
        save_data(df2)
        st.sidebar.success("Saved successfully!")
        rerun_app()

    st.sidebar.markdown("---")

    if st.sidebar.button("🏠 Go to Menu", use_container_width=True):
        go_to("Menu", "page-anim-slide")

    if st.sidebar.button("📊 Dashboard", use_container_width=True):
        go_to("Dashboard", "page-anim-fade")

    if st.sidebar.button("💼 Portfolio View", use_container_width=True):
        go_to("Portfolio", "page-anim-slide")

    if st.sidebar.button("📈 Projections", use_container_width=True):
        go_to("Projections", "page-anim-zoom")

    if st.sidebar.button("🗂 Data Center", use_container_width=True):
        go_to("Data", "page-anim-fade")

    st.sidebar.markdown("---")

    with st.sidebar.expander("Danger Zone"):
        st.warning("Hii itafuta records zote kwenye CSV.")
        confirm = st.checkbox("I understand, delete all data")
        if st.button("Delete all data", key="delete_all_data"):
            if confirm:
                if DATA_FILE.exists():
                    DATA_FILE.unlink()
                st.success("All data deleted.")
                rerun_app()
            else:
                st.error("Tick checkbox first.")

    st.sidebar.markdown("---")

    if st.sidebar.button("🚪 Logout", use_container_width=True):
        st.session_state.authenticated = False
        st.session_state.current_page = "Login"
        st.session_state.transition_class = "page-anim-fade"
        rerun_app()

# =========================
# MENU PAGE
# =========================
def render_menu():
    st.markdown(f'<div class="{st.session_state.transition_class}">', unsafe_allow_html=True)
    st.markdown('<div class="big-title">Investment Menu</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtle-text">Select a section to manage your portfolio, performance, projections, and saved records.</div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("""
        <div class="menu-card">
            <h3>Dashboard</h3>
            <p>
                Muhtasari wa Total Amount All Funds, profit/loss ya day, week, month, year,
                graphs, na current distribution.
            </p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Open Dashboard", key="menu_dashboard", use_container_width=True):
            go_to("Dashboard", "page-anim-fade")

    with c2:
        st.markdown("""
        <div class="menu-card">
            <h3>Portfolio View</h3>
            <p>
                Angalia kila account separately kwa muonekano neat: balance, return rate,
                faida/hasara kwa periods tofauti, na comparison.
            </p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Open Portfolio View", key="menu_portfolio", use_container_width=True):
            go_to("Portfolio", "page-anim-slide")

    c3, c4 = st.columns(2)
    with c3:
        st.markdown("""
        <div class="menu-card">
            <h3>Projections</h3>
            <p>
                Mwaka 1 hadi 10, compounding daily au monthly, pamoja na monthly top-up assumptions.
            </p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Open Projections", key="menu_proj", use_container_width=True):
            go_to("Projections", "page-anim-zoom")

    with c4:
        st.markdown("""
        <div class="menu-card">
            <h3>Data Center</h3>
            <p>
                Angalia raw data, download CSV, na review entries zote ulizoweka bila kupoteza records.
            </p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Open Data Center", key="menu_data", use_container_width=True):
            go_to("Data", "page-anim-fade")

    st.markdown('</div>', unsafe_allow_html=True)

# =========================
# DASHBOARD PAGE
# =========================
def render_dashboard(df):
    st.markdown(f'<div class="{st.session_state.transition_class}">', unsafe_allow_html=True)
    st.markdown('<div class="big-title">Investment Dashboard</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtle-text">Track portfolio value, profit/loss, account performance, and long-term growth.</div>', unsafe_allow_html=True)

    if df.empty:
        st.warning("Bado hujaingiza data.")
        st.markdown('</div>', unsafe_allow_html=True)
        return

    latest = get_latest_balances(df)
    latest_date = df["date"].max()

    total_current = float(latest["balance"].sum())
    total_deposit = float(df["deposit"].sum())
    total_withdrawal = float(df["withdrawal"].sum())

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        render_metric_card("Total Amount All Funds", money(total_current), "Current total across all accounts", "metric-gold")
    with col2:
        render_metric_card("Total Deposits Recorded", money(total_deposit), "All deposits saved in the system", "metric-blue")
    with col3:
        render_metric_card("Total Withdrawals Recorded", money(total_withdrawal), "All withdrawals saved in the system", "metric-purple")
    with col4:
        render_metric_card("Latest Record Date", latest_date.strftime("%d %b %Y"), "Most recent saved date", "metric-blue")

    st.markdown("<hr>", unsafe_allow_html=True)

    st.subheader("Profit / Loss Indicators — Total")
    periods = ["Day", "Week", "Month", "Year"]
    results = {}

    cols = st.columns(4)
    for i, p in enumerate(periods):
        total_pl, detail_df = calculate_profit_loss(df, latest_date, p)
        results[p] = detail_df

        with cols[i]:
            render_metric_card(
                f"{p} Total P/L",
                signed_money(total_pl) if total_pl is not None else "N/A",
                status_label(total_pl),
                status_class(total_pl)
            )

    st.markdown("<hr>", unsafe_allow_html=True)

    selected_period = st.selectbox("Choose period for detailed view", periods, index=0)
    detail_df = results.get(selected_period)

    if detail_df is not None:
        st.subheader(f"{selected_period} Profit / Loss — Each Account Separately")
        acc_cols = st.columns(len(detail_df))

        for idx, (_, row) in enumerate(detail_df.iterrows()):
            with acc_cols[idx]:
                render_metric_card(
                    row["account"],
                    signed_money(row["profit_loss_amount"]),
                    f'{row["status"]} | {pd.to_datetime(row["from_date"]).strftime("%d %b %Y")} → {pd.to_datetime(row["to_date"]).strftime("%d %b %Y")}',
                    status_class(row["profit_loss_amount"])
                )

        st.dataframe(
            detail_df[[
                "account",
                "from_date",
                "to_date",
                "previous_balance",
                "current_balance",
                "deposits_in_period",
                "withdrawals_in_period",
                "profit_loss_amount",
                "status"
            ]],
            use_container_width=True
        )

        fig_pl = px.bar(
            detail_df,
            x="account",
            y="profit_loss_amount",
            color="status",
            text_auto=".2f",
            title=f"{selected_period} Profit / Loss by Account"
        )
        fig_pl.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="white")
        )
        st.plotly_chart(fig_pl, use_container_width=True)

    st.markdown("<hr>", unsafe_allow_html=True)

    left, right = st.columns(2)

    with left:
        st.subheader("Latest Balance by Account")
        st.dataframe(
            latest[["account", "balance", "annual_rate_percent", "date"]],
            use_container_width=True
        )

    with right:
        fig_pie = px.pie(
            latest,
            names="account",
            values="balance",
            title="Current Distribution of Funds"
        )
        fig_pie.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(color="white")
        )
        st.plotly_chart(fig_pie, use_container_width=True)

    st.markdown("<hr>", unsafe_allow_html=True)

    st.subheader("Balance Trend")
    fig_line = px.line(
        df,
        x="date",
        y="balance",
        color="account",
        markers=True,
        title="Balance Trend by Account"
    )
    fig_line.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white")
    )
    st.plotly_chart(fig_line, use_container_width=True)

    total_trend = (
        df.groupby("date", as_index=False)["balance"]
        .sum()
        .rename(columns={"balance": "total_balance"})
    )
    fig_total = px.line(
        total_trend,
        x="date",
        y="total_balance",
        markers=True,
        title="Total Amount All Funds Over Time"
    )
    fig_total.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white")
    )
    st.plotly_chart(fig_total, use_container_width=True)

    st.markdown('</div>', unsafe_allow_html=True)

# =========================
# PORTFOLIO PAGE
# =========================
def render_portfolio(df):
    st.markdown(f'<div class="{st.session_state.transition_class}">', unsafe_allow_html=True)
    st.markdown('<div class="big-title">Portfolio View</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtle-text">Account-level performance with balances, returns, and profit/loss indicators.</div>', unsafe_allow_html=True)

    if df.empty:
        st.warning("No data yet.")
        st.markdown('</div>', unsafe_allow_html=True)
        return

    latest = get_latest_balances(df)
    latest_date = df["date"].max()

    periods = ["Day", "Week", "Month", "Year"]
    period_choice = st.selectbox("Select period for account profit/loss cards", periods, index=0, key="portfolio_period")
    total_pl, detail_df = calculate_profit_loss(df, latest_date, period_choice)

    account_list = list(latest["account"])

    for account in account_list:
        account_latest = latest[latest["account"] == account].iloc[0]
        account_pl = None

        if detail_df is not None:
            temp = detail_df[detail_df["account"] == account]
            if not temp.empty:
                account_pl = float(temp.iloc[0]["profit_loss_amount"])

        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        c1, c2, c3 = st.columns(3)

        with c1:
            render_metric_card(
                account,
                money(float(account_latest["balance"])),
                "Current balance",
                "metric-blue"
            )

        with c2:
            render_metric_card(
                f"{period_choice} Profit/Loss",
                signed_money(account_pl) if account_pl is not None else "N/A",
                status_label(account_pl),
                status_class(account_pl)
            )

        with c3:
            render_metric_card(
                "Annual Return %",
                f'{float(account_latest["annual_rate_percent"]):,.2f}%',
                "Expected annual return",
                "metric-purple"
            )
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# =========================
# PROJECTIONS PAGE
# =========================
def render_projections(df):
    st.markdown(f'<div class="{st.session_state.transition_class}">', unsafe_allow_html=True)
    st.markdown('<div class="big-title">Future Projections</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtle-text">Projection for 1 to 10 years with compounding and optional monthly top-ups.</div>', unsafe_allow_html=True)

    if df.empty:
        st.warning("No data yet.")
        st.markdown('</div>', unsafe_allow_html=True)
        return

    latest = get_latest_balances(df)

    compound_type = st.selectbox("Compounding type", ["daily", "monthly"], index=0)

    monthly_topups = {}
    st.subheader("Monthly Top-up Assumptions")
    topup_cols = st.columns(len(ACCOUNTS))

    for idx, account in enumerate(ACCOUNTS):
        with topup_cols[idx]:
            monthly_topups[account] = st.number_input(
                f"{account}",
                min_value=0.0,
                value=0.0,
                step=1000.0,
                format="%.2f",
                key=f"topup_{account}"
            )

    projection_rows = []

    for _, row in latest.iterrows():
        account = row["account"]
        start_balance = float(row["balance"])
        annual_rate = float(row["annual_rate_percent"])
        monthly_topup = float(monthly_topups.get(account, 0.0))

        for year in range(1, 11):
            projected = project_balance(
                start_balance=start_balance,
                annual_rate_percent=annual_rate,
                years=year,
                monthly_topup=monthly_topup,
                compound_type=compound_type
            )

            projection_rows.append({
                "year": year,
                "account": account,
                "projected_balance": projected,
                "annual_rate_percent": annual_rate,
                "monthly_topup": monthly_topup
            })

    projection_df = pd.DataFrame(projection_rows)
    total_projection = (
        projection_df.groupby("year", as_index=False)["projected_balance"]
        .sum()
        .rename(columns={"projected_balance": "total_projected_balance"})
    )

    c1, c2 = st.columns(2)
    with c1:
        st.dataframe(projection_df, use_container_width=True)
    with c2:
        st.dataframe(total_projection, use_container_width=True)

    fig_projection = px.line(
        projection_df,
        x="year",
        y="projected_balance",
        color="account",
        markers=True,
        title="Projected Growth by Account"
    )
    fig_projection.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white")
    )
    st.plotly_chart(fig_projection, use_container_width=True)

    fig_total = px.line(
        total_projection,
        x="year",
        y="total_projected_balance",
        markers=True,
        title="Projected Total Amount All Funds"
    )
    fig_total.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white")
    )
    st.plotly_chart(fig_total, use_container_width=True)

    st.markdown('</div>', unsafe_allow_html=True)

# =========================
# DATA PAGE
# =========================
def render_data_page(df):
    st.markdown(f'<div class="{st.session_state.transition_class}">', unsafe_allow_html=True)
    st.markdown('<div class="big-title">Data Center</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtle-text">Review all saved entries and download your CSV backup.</div>', unsafe_allow_html=True)

    if df.empty:
        st.warning("No data available.")
        st.markdown('</div>', unsafe_allow_html=True)
        return

    st.dataframe(
        df.sort_values(["date", "account"], ascending=[False, True]),
        use_container_width=True
    )

    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download data as CSV",
        data=csv,
        file_name="investment_data_backup.csv",
        mime="text/csv"
    )
    st.markdown('</div>', unsafe_allow_html=True)

# =========================
# ROUTER
# =========================
if not st.session_state.authenticated:
    render_login()
else:
    render_sidebar(df)

    page = st.session_state.current_page

    if page == "Menu":
        render_menu()
    elif page == "Dashboard":
        render_dashboard(df)
    elif page == "Portfolio":
        render_portfolio(df)
    elif page == "Projections":
        render_projections(df)
    elif page == "Data":
        render_data_page(df)
    else:
        render_menu()
