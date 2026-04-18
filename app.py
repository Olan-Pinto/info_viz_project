import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from pathlib import Path

# ── Palette ──────────────────────────────────────────────────────────────────
ACCENT      = "#6C63FF"
BG          = "#FFFFFF"
CARD_BG     = "#FAFAFA"
SURFACE     = "#F0F0F8"
TEXT        = "#1A1A2E"
SUBTEXT     = "#666680"
GRID        = "#E5E5EE"
RED         = "#E8405A"
GREEN       = "#00A896"
AMBER       = "#F4820A"
DATA_DIR    = Path("data")

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="The AI Revolution: How Fast Is It Really Moving?",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Global CSS ────────────────────────────────────────────────────────────────
st.markdown(f"""
<style>
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap');

  html, body, [class*="css"] {{
    font-family: 'Inter', sans-serif;
    background-color: {BG};
    color: {TEXT};
  }}

  .stApp {{ background-color: {BG}; }}

  /* Hide default Streamlit elements */
  #MainMenu, footer, header {{ visibility: hidden; }}

  .hero-title {{
    font-size: 2.4rem;
    font-weight: 800;
    color: {TEXT};
    line-height: 1.2;
    margin-bottom: 0.4rem;
  }}
  .hero-title span {{ color: {ACCENT}; }}

  .hero-sub {{
    font-size: 1.0rem;
    color: {SUBTEXT};
    margin-bottom: 2.5rem;
    max-width: 680px;
  }}

  .chart-headline {{
    font-size: 1.35rem;
    font-weight: 700;
    color: {TEXT};
    margin: 0.2rem 0 0.5rem 0;
    line-height: 1.3;
  }}

  .chart-insight {{
    font-size: 0.9rem;
    color: {SUBTEXT};
    border-left: 3px solid {ACCENT};
    padding: 0.35rem 0 0.35rem 0.9rem;
    margin: 0.4rem 0 2.5rem 0;
    line-height: 1.65;
    background-color: {SURFACE};
    border-radius: 0 4px 4px 0;
  }}

  .section-num {{
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.14em;
    color: {ACCENT};
    text-transform: uppercase;
    margin-bottom: 0.1rem;
    opacity: 0.8;
  }}

  .divider {{
    height: 1px;
    background: {GRID};
    margin: 0.5rem 0 2.5rem 0;
  }}
</style>
""", unsafe_allow_html=True)

# ── Hero Header ───────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-title">The AI Revolution:<br><span>How Fast Is It Really Moving?</span></div>
<div class="hero-sub">
  Five charts — money, performance, geography, community, and trust —
  that trace how AI went from a research curiosity to a global force.
</div>
""", unsafe_allow_html=True)


# ── Helper: base layout dict ──────────────────────────────────────────────────
def base_layout(height=420, legend_y=-0.18, **overrides):
    layout = dict(
        height=height,
        paper_bgcolor=BG,
        plot_bgcolor=CARD_BG,
        font=dict(color=TEXT, family="Inter, sans-serif", size=13),
        xaxis=dict(
            gridcolor=GRID, zerolinecolor=GRID,
            tickfont=dict(color=SUBTEXT, size=12),
            title_font=dict(color=SUBTEXT, size=12),
        ),
        yaxis=dict(
            gridcolor=GRID, zerolinecolor=GRID,
            tickfont=dict(color=SUBTEXT, size=12),
            title_font=dict(color=SUBTEXT, size=12),
        ),
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(color=SUBTEXT, size=12),
            orientation="h",
            y=legend_y,
        ),
        margin=dict(t=24, b=60, l=64, r=24),
        hovermode="x unified",
    )
    layout.update(overrides)
    return layout


# ═══════════════════════════════════════════════════════════════════════════════
# CHART 1 — Investment
# ═══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-num">01 — Follow the Money</div>', unsafe_allow_html=True)
st.markdown('<div class="chart-headline">The World Is Betting Trillions on AI — and the Bets Keep Getting Bigger</div>', unsafe_allow_html=True)

df_inv = pd.read_csv(DATA_DIR / "economics" / "fig_4.2.1.csv")

type_colors = {
    "Private Investment": ACCENT,
    "Merger/Acquisition": RED,
    "Public Offering":    GREEN,
    "Minority Stake":     AMBER,
}

fig1 = go.Figure()
for itype, color in type_colors.items():
    sub = df_inv[df_inv["Event Type"] == itype]
    fig1.add_trace(go.Bar(
        x=sub["Year"],
        y=sub["Funding in USD (billions)"],
        name=itype,
        marker_color=color,
        marker_line_width=0,
        hovertemplate=f"<b>{itype}</b>: $%{{y:.1f}}B<extra></extra>",
    ))

fig1.update_layout(
    **base_layout(height=430, legend_y=-0.18),
    barmode="stack",
    xaxis_title="Year",
    yaxis_title="Funding (USD billions)",
    bargap=0.25,
)
st.plotly_chart(fig1, use_container_width=True)

st.markdown(
    '<div class="chart-insight">'
    'Private investment in AI hit <b>$344 billion in 2025</b> alone — '
    '66× higher than in 2013 — as capital from venture capital, M&A, and public markets '
    'all converged on the same bet.'
    '</div>',
    unsafe_allow_html=True,
)
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# CHART 2 — Benchmark Performance
# ═══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-num">02 — What Did That Money Buy?</div>', unsafe_allow_html=True)
st.markdown('<div class="chart-headline">AI Has Already Crossed the Human Performance Bar on Test After Test</div>', unsafe_allow_html=True)

df_bench = pd.read_csv(DATA_DIR / "technical performance" / "fig_2.1.1.csv")
df_bench["Method"] = df_bench["Method"].str.replace(r"<[^>]+>", " ", regex=True).str.strip()

benchmarks = sorted(df_bench["Benchmark"].unique())
palette = [ACCENT, RED, GREEN, AMBER, "#C084FC", "#38BDF8", "#FB923C", "#4ADE80", "#F472B6"]
bm_color = {bm: palette[i % len(palette)] for i, bm in enumerate(benchmarks)}

fig2 = go.Figure()

# Human baseline
fig2.add_hline(
    y=1.0,
    line_dash="dot",
    line_color=RED,
    line_width=1.8,
    annotation_text="  Human baseline",
    annotation_position="right",
    annotation_font=dict(color=RED, size=11),
)

for bm in benchmarks:
    sub = df_bench[df_bench["Benchmark"] == bm].sort_values("Year")
    fig2.add_trace(go.Scatter(
        x=sub["Year"],
        y=sub["Perfomance relative to the human baseline"],
        mode="lines+markers",
        name=bm,
        line=dict(color=bm_color[bm], width=2),
        marker=dict(size=7, color=bm_color[bm], line=dict(width=1.5, color=BG)),
        hovertemplate=(
            "<b>" + bm + "</b><br>"
            "Year: %{x}<br>"
            "Performance: %{y:.2f}× human<br>"
            "<i>%{text}</i><extra></extra>"
        ),
        text=sub["Method"],
    ))

fig2.update_layout(
    **base_layout(height=460, legend_y=-0.22),
    xaxis_title="Year",
    yaxis_title="Performance relative to human (1.0 = human level)",
    yaxis_tickformat=".1f",
)
st.plotly_chart(fig2, use_container_width=True)

st.markdown(
    '<div class="chart-insight">'
    'Across image recognition, language comprehension, maths olympiads, and software '
    'engineering, AI crossed the human performance threshold — sometimes within just '
    '<b>two or three years</b> of first attempting a benchmark.'
    '</div>',
    unsafe_allow_html=True,
)
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# CHART 3 — Notable Models by Region
# ═══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-num">03 — Who\'s Building It?</div>', unsafe_allow_html=True)
st.markdown('<div class="chart-headline">The AI Race Has Gone Global — and China Is Closing the Gap Fast</div>', unsafe_allow_html=True)

df_models = pd.read_csv(DATA_DIR / "Research and Development" / "fig_1.1.2.csv")

region_style = {
    "United States": dict(color=ACCENT,  width=3,   dash="solid"),
    "China":         dict(color=RED,     width=3,   dash="solid"),
    "Europe":        dict(color=GREEN,   width=2.5, dash="solid"),
}

fig3 = go.Figure()
for region, style in region_style.items():
    sub = df_models[df_models["Label"] == region].sort_values("Year")
    fig3.add_trace(go.Scatter(
        x=sub["Year"],
        y=sub["Number of notable AI models"],
        mode="lines+markers",
        name=region,
        line=style,
        marker=dict(size=7, color=style["color"], line=dict(width=1.5, color=BG)),
        hovertemplate=f"<b>{region}</b>: %{{y}} models ({{%{{x}}}})<extra></extra>",
    ))

fig3.update_layout(
    **base_layout(height=420, legend_y=-0.15),
    xaxis_title="Year",
    yaxis_title="Number of Notable AI Models",
)
st.plotly_chart(fig3, use_container_width=True)

st.markdown(
    '<div class="chart-insight">'
    "China produced <b>30 notable AI models in 2025</b> — matching the US output and "
    "reversing a decade of American dominance, signalling that AI leadership is now a "
    "genuinely contested global race."
    '</div>',
    unsafe_allow_html=True,
)
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# CHART 4 — GitHub Projects
# ═══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-num">04 — The Builder Explosion</div>', unsafe_allow_html=True)
st.markdown('<div class="chart-headline">Millions of Developers Are Building With AI — Right Now</div>', unsafe_allow_html=True)

df_gh = pd.read_csv(DATA_DIR / "Research and Development" / "fig_1.5.1.csv")

fig4 = go.Figure()
fig4.add_trace(go.Scatter(
    x=df_gh["Year"],
    y=df_gh["Number of AI projects (in millions)"],
    mode="lines+markers",
    name="AI Projects on GitHub",
    line=dict(color=ACCENT, width=3),
    marker=dict(size=8, color=ACCENT, line=dict(width=2, color=BG)),
    fill="tozeroy",
    fillcolor="rgba(108,99,255,0.12)",
    hovertemplate="<b>%{y:.2f}M</b> AI projects in %{x}<extra></extra>",
))

fig4.update_layout(
    **base_layout(height=390, legend_y=-0.15),
    showlegend=False,
    xaxis_title="Year",
    yaxis_title="AI Projects on GitHub (millions)",
)
st.plotly_chart(fig4, use_container_width=True)

st.markdown(
    '<div class="chart-insight">'
    "AI projects on GitHub grew from near zero in 2011 to <b>5.6 million in 2025</b> — "
    "this isn't just big tech labs anymore; everyday developers worldwide are building "
    "AI-powered tools at a scale that simply didn't exist five years ago."
    '</div>',
    unsafe_allow_html=True,
)
st.markdown('<div class="divider"></div>', unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# CHART 5 — Public vs Expert Opinion by Category
# ═══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-num">05 — What Do People Expect AI to Change?</div>', unsafe_allow_html=True)
st.markdown('<div class="chart-headline">Experts See a Revolution Everywhere — The Public Is Far Less Sure</div>', unsafe_allow_html=True)

df_op = pd.read_csv(DATA_DIR / "Public Opinion" / "fig_9.2.1.csv")

# Sort categories by expert opinion descending for a clean read
cat_order = (
    df_op[df_op["Label"] == "AI experts"]
    .sort_values("Percentage", ascending=True)["Category"]
    .tolist()
)

fig5 = go.Figure()

group_styles = {
    "AI experts":   dict(color=ACCENT,  pattern_shape=""),
    "U.S. adults":  dict(color=SUBTEXT, pattern_shape=""),
}

for label, style in group_styles.items():
    sub = df_op[df_op["Label"] == label].set_index("Category").reindex(cat_order).reset_index()
    fig5.add_trace(go.Bar(
        y=sub["Category"],
        x=sub["Percentage"],
        name=label,
        orientation="h",
        marker=dict(
            color=style["color"],
            line=dict(width=0),
        ),
        hovertemplate=f"<b>{label}</b>: %{{x}}%<extra></extra>",
    ))

fig5.update_layout(
    **base_layout(height=460, legend_y=-0.12),
    barmode="group",
    bargroupgap=0.12,
    bargap=0.28,
    xaxis_ticksuffix="%",
    xaxis_range=[0, 100],
    xaxis_title="% Who Say AI Will Have a Major Impact",
    yaxis_gridcolor="rgba(0,0,0,0)",
    yaxis_tickfont=dict(color=TEXT, size=12),
    yaxis_title="",
    margin_l=180,
)
st.plotly_chart(fig5, use_container_width=True)

st.markdown(
    '<div class="chart-insight">'
    "AI experts expect dramatic impact on healthcare (84%) and jobs (73%), "
    "but <b>fewer than half of U.S. adults agree</b> on any category — "
    "a stark perception gap that will shape how society responds to the changes already underway."
    '</div>',
    unsafe_allow_html=True,
)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown(f"""
<div style="margin-top:3rem; padding-top:1.5rem; border-top:1px solid {GRID};
     color:{SUBTEXT}; font-size:0.8rem; text-align:center;">
  Data sources: AI Index Report — Stanford HAI &nbsp;|&nbsp;
  Charts built with Plotly &nbsp;·&nbsp; Dashboard built with Streamlit
</div>
""", unsafe_allow_html=True)
