"""CareerMatch - run with:  streamlit run app.py"""
from html import escape

import plotly.graph_objects as go
import streamlit as st

import career_math as cm

SKILLS, CAREERS = cm.load_profiles()
DEFAULTS = [9, 8, 7, 6, 9, 5]
SKILL_ICONS = {
    "Programming": "⌘",
    "Mathematics": "∑",
    "Creativity": "✦",
    "Communication": "◌",
    "Logical Thinking": "◎",
    "Leadership": "↗",
}
IMPROVEMENT_TIPS = {
    "Programming": [
        "Build a small project related to your target career and add one feature at a time.",
        "Solve a coding problem regularly, then explain your approach and test edge cases.",
        "Revisit an old project: refactor one part and track the change with version control.",
    ],
    "Mathematics": [
        "Practice problems that use data or calculations from your target career.",
        "Write out each step in a solution and check it with a second method.",
        "Review a concept you find difficult, then apply it to a new practice problem.",
    ],
    "Creativity": [
        "Create two different solutions to the same design or work challenge.",
        "Keep a short idea journal and turn one idea each week into a rough prototype.",
        "Ask someone to review your work and use their feedback to make a second version.",
    ],
    "Communication": [
        "Explain a project or idea in two minutes, then ask a listener what was unclear.",
        "Practice writing concise updates with the goal, progress, and next step.",
        "Join a discussion or presentation practice and request one specific piece of feedback.",
    ],
    "Logical Thinking": [
        "Break a complex problem into smaller steps before choosing a solution.",
        "Practice reasoning puzzles or debugging exercises and explain why each step follows.",
        "Compare two possible solutions and note their assumptions and trade-offs.",
    ],
    "Leadership": [
        "Coordinate a small group task with clear owners, deadlines, and check-ins.",
        "Volunteer to lead a project and ask teammates for feedback afterward.",
        "Practice delegating a task, then support the owner without taking it back over.",
    ],
}

st.set_page_config(page_title="SkillVector AI | Career Discovery", page_icon="🎯", layout="wide")
st.markdown(
    """
    <style>
    @import url("https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap");

    :root {
        --ink: #0f172a;
        --muted: #64748b;
        --accent: #0f2c8c;
        --accent-bright: #1e40af;
        --accent-strong: #0a1f66;
        --terracotta: #b8431b;
        --terracotta-soft: rgba(184, 67, 27, 0.1);
        --cobalt-soft: rgba(15, 44, 140, 0.08);
        --line: #e2e8f0;
        --glass: #ffffff;
        --shadow: 0 10px 30px rgba(15, 23, 42, .05), 0 1px 3px rgba(15, 23, 42, .03);
        --ease: cubic-bezier(.2, .8, .2, 1);
    }
    html { scroll-behavior: smooth; }
    .stApp {
        background:
            radial-gradient(ellipse at 12% 0%, rgba(15, 44, 140, .04), transparent 42%),
            radial-gradient(ellipse at 88% 0%, rgba(184, 67, 27, .03), transparent 38%),
            #f4f6fb;
        color: var(--ink);
        font-family: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    }
    .block-container {
        position: relative;
        z-index: 1;
    }
    header[data-testid="stHeader"] {
        display: none !important;
    }
    .block-container {
        width: 100% !important;
        max-width: 1440px !important;
        margin: 0 auto !important;
        padding: .15rem clamp(.85rem, 2.4vw, 1.8rem) 3rem !important;
    }
    [data-testid="stAppViewContainer"] { color: var(--ink); }
    h1, h2, h3, h4 {
        color: var(--ink);
        font-family: "Plus Jakarta Sans", "Inter", sans-serif;
        letter-spacing: -.025em;
        font-weight: 700;
    }
    h1 { line-height: 1.08; }
    h2 { margin: .3rem 0 .35rem; }
    p, [data-testid="stCaptionContainer"], label {
        color: var(--muted);
        line-height: 1.65;
    }
    div[data-testid="stWidgetLabel"] p {
        color: var(--ink) !important;
        font-weight: 600;
        opacity: 1 !important;
    }
    [data-testid="stCaptionContainer"] p { color: var(--muted); }
    a {
        color: var(--accent);
        transition: color .25s var(--ease);
    }
    a:hover { color: var(--accent-strong); }
    #skill-studio, #career-tabs, #growth-planner { scroll-margin-top: 120px; }
    @keyframes section-focus-ring {
        0% { box-shadow: 0 0 0 0 rgba(15, 44, 140, 0.28); }
        50% { box-shadow: 0 0 0 8px rgba(15, 44, 140, 0.10); }
        100% { box-shadow: 0 0 0 0 rgba(15, 44, 140, 0); }
    }
    .section-arrived {
        animation: section-focus-ring 0.9s cubic-bezier(0.22, 1, 0.36, 1);
        border-radius: 18px;
    }
    .scroll-reveal {
        opacity: 0;
        transform: translateY(18px);
        transition: opacity 0.55s cubic-bezier(0.22, 1, 0.36, 1),
                    transform 0.55s cubic-bezier(0.22, 1, 0.36, 1);
    }
    .scroll-reveal.is-visible {
        opacity: 1;
        transform: translateY(0);
    }
    .st-key-site-nav {
        position: sticky;
        top: .5rem;
        z-index: 50;
        margin: 0 0 .85rem;
        padding: .4rem .8rem;
        border: 1px solid rgba(255, 255, 255, .76);
        border-radius: 19px;
        background: rgba(255, 255, 255, .77);
        box-shadow: 0 10px 30px rgba(15, 23, 42, .07);
        backdrop-filter: blur(22px);
    }
    .st-key-site-nav [data-testid="stHorizontalBlock"] {
        align-items: center;
        gap: .35rem;
    }
    .nav-brand {
        display: flex;
        align-items: center;
        gap: .65rem;
        color: var(--ink);
        font-family: "Plus Jakarta Sans", sans-serif;
        font-size: 1rem;
        font-weight: 750;
        white-space: nowrap;
    }
    .st-key-nav-growth div.stButton > button {
        min-height: 2rem;
        padding: .1rem .2rem;
        border: 0 !important;
        border-radius: 8px;
        background: transparent !important;
        color: #475569 !important;
        box-shadow: none !important;
        font-size: .84rem;
    }
    .st-key-nav-growth div.stButton > button p { color: #475569 !important; }
    .st-key-nav-growth div.stButton > button:hover {
        transform: none;
        background: rgba(99, 102, 241, .08) !important;
        color: #4f46e5 !important;
        box-shadow: none;
    }
    .brand-mark {
        display: grid;
        width: 2.15rem;
        height: 2.15rem;
        place-items: center;
        border-radius: 11px;
        background: linear-gradient(140deg, #6366f1, #8b5cf6 48%, #10b981);
        box-shadow: 0 5px 14px rgba(99, 102, 241, .22);
    }
    .nav-link-row {
        display: flex;
        align-items: center;
        justify-content: center;
        gap: clamp(.65rem, 2vw, 1.55rem);
        min-height: 2.4rem;
    }
    .nav-link-row a {
        color: #475569;
        font-size: .84rem;
        font-weight: 600;
        text-decoration: none;
        white-space: nowrap;
        transition: color .2s var(--ease);
    }
    .nav-link-row a:hover { color: #4f46e5; }
    .st-key-nav-launch div.stButton > button {
        min-height: 2.55rem;
        padding: .45rem .8rem;
        border-radius: 999px;
        font-size: .82rem;
        white-space: nowrap;
    }
    [data-testid="stMetric"] {
        padding: .65rem 0 0;
        background: transparent;
        border: 0;
        box-shadow: none;
    }
    [data-testid="stMetricLabel"] { color: var(--muted); }
    [data-testid="stMetricValue"] {
        color: var(--accent-strong);
        font-family: "JetBrains Mono", monospace;
        font-weight: 700;
    }
    [data-testid="stPlotlyChart"] {
        padding: .4rem;
        border-radius: 20px;
    }
    [data-testid="stPlotlyChart"]:hover {
        background: rgba(248, 250, 252, .62);
    }
    .st-key-hero-panel {
        position: relative;
        overflow: hidden;
        margin: 0 0 1rem;
        padding: clamp(1.2rem, 2.8vw, 2rem);
        border: 1px solid rgba(255, 255, 255, .88);
        border-radius: 28px;
        background:
            radial-gradient(ellipse at 100% 0%, rgba(224, 231, 255, .52), transparent 36%),
            radial-gradient(ellipse at 2% 100%, rgba(209, 250, 229, .38), transparent 42%),
            rgba(255, 255, 255, .76);
        box-shadow: 0 12px 40px rgba(79, 70, 229, .065);
        backdrop-filter: blur(24px);
        animation: rise-in .65s var(--ease) both;
    }
    .st-key-hero-panel:before {
        content: "";
        position: absolute;
        width: 360px;
        height: 360px;
        top: -245px;
        right: -120px;
        border: 1px solid rgba(30, 64, 175, .12);
        border-radius: 50%;
        box-shadow: 0 0 0 34px rgba(30, 64, 175, .035),
            0 0 0 70px rgba(14, 165, 233, .025);
        pointer-events: none;
    }
    .hero-badge, .module-badge, .live-label, .card-eyebrow {
        display: inline-flex;
        align-items: center;
        gap: .45rem;
        color: var(--accent-strong);
        font-size: .7rem;
        font-weight: 700;
        letter-spacing: .13em;
        text-transform: uppercase;
    }
    .hero-badge {
        padding: .42rem .7rem;
        border: 1px solid rgba(99, 102, 241, .16);
        border-radius: 999px;
        background: linear-gradient(100deg, rgba(238, 242, 255, .9), rgba(236, 253, 245, .8));
        color: #4f46e5;
        background-size: 200% 100%;
        animation: badge-shimmer 4s ease-in-out infinite;
    }
    .hero-title {
        margin: .65rem 0 .5rem;
        color: var(--ink);
        font-family: "Plus Jakarta Sans", sans-serif;
        font-size: clamp(2.1rem, 3.7vw, 3.2rem);
        font-weight: 800;
        line-height: 1.07;
        letter-spacing: -.045em;
    }
    .hero-title span {
        color: #6366f1;
        background: linear-gradient(100deg, #6366f1 5%, #8b5cf6 48%, #10b981 100%);
        background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .hero-copy {
        max-width: 38rem;
        margin: 0;
        color: var(--muted);
        font-size: 1rem;
        line-height: 1.7;
    }
    .hero-cta-row {
        display: flex;
        align-items: center;
        gap: .7rem;
        margin-top: .9rem;
    }
    .hero-stats {
        display: grid;
        max-width: 33rem;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: .55rem;
        margin-top: 1rem;
    }
    .hero-stat {
        padding: .65rem .75rem;
        border-left: 2px solid rgba(99, 102, 241, .36);
        border-radius: 0 10px 10px 0;
        background: linear-gradient(90deg, rgba(238, 242, 255, .55), rgba(255,255,255,0));
    }
    .hero-stat strong {
        display: block;
        color: var(--ink);
        font-family: "JetBrains Mono", monospace;
        font-size: .95rem;
    }
    .hero-stat span {
        display: block;
        margin-top: .15rem;
        color: var(--muted);
        font-size: .69rem;
        line-height: 1.35;
    }
    .hero-secondary {
        display: inline-flex;
        min-height: 2.8rem;
        align-items: center;
        justify-content: center;
        padding: .55rem 1rem;
        border: 1px solid rgba(148, 163, 184, .28);
        border-radius: 12px;
        background: rgba(255, 255, 255, .68);
        color: #334155;
        font-size: .9rem;
        font-weight: 650;
        text-decoration: none;
        backdrop-filter: blur(12px);
        transition: transform .25s var(--ease), box-shadow .25s var(--ease);
    }
    .hero-secondary:hover {
        transform: translateY(-2px);
        color: #4f46e5;
        box-shadow: 0 8px 20px rgba(15, 23, 42, .08);
    }
    .st-key-hero-preview {
        position: relative;
        z-index: 1;
        margin-top: .6rem;
        padding: .5rem .65rem .25rem;
        border: 1px solid rgba(255, 255, 255, .86);
        border-radius: 22px;
        background: rgba(255, 255, 255, .6);
        box-shadow: 0 18px 40px rgba(15, 23, 42, .07);
        backdrop-filter: blur(18px);
        animation: float-card 7s ease-in-out infinite;
    }
    .hero-skill-pills {
        display: flex;
        flex-wrap: wrap;
        gap: .4rem;
        padding: .25rem .2rem .4rem;
    }
    .hero-skill-pill {
        display: inline-flex;
        align-items: center;
        gap: .35rem;
        padding: .32rem .55rem;
        border: 1px solid rgba(148, 163, 184, .2);
        border-radius: 999px;
        background: rgba(255, 255, 255, .84);
        color: #475569;
        font-size: .7rem;
        font-weight: 600;
        box-shadow: 0 4px 12px rgba(15, 23, 42, .045);
    }
    .hero-skill-pill b {
        color: #0f172a;
        font-family: "JetBrains Mono", monospace;
    }
    .st-key-live-summary {
        position: relative;
        z-index: 1;
        padding: 1rem;
        border: 1px solid rgba(255, 255, 255, .92);
        border-radius: 22px;
        background: rgba(248, 250, 252, .72);
        box-shadow: 0 14px 32px rgba(15, 23, 42, .07);
        backdrop-filter: blur(18px);
    }
    .live-label { color: #64748b; letter-spacing: .1em; }
    .live-vector {
        display: block;
        margin: .7rem 0 .9rem;
        padding: .8rem .9rem;
        overflow-wrap: anywhere;
        border: 1px solid rgba(15, 44, 140, .15);
        border-radius: 14px;
        background: rgba(209, 250, 229, .42);
        color: #0a1f66;
        font-family: "JetBrains Mono", monospace;
        font-size: .9rem;
        font-weight: 600;
        animation: vector-pulse .5s var(--ease) both;
    }
    .live-match {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: .75rem;
        padding-top: .75rem;
        border-top: 1px solid rgba(148, 163, 184, .22);
    }
    .live-match span { color: var(--muted); font-size: .82rem; }
    .live-match strong {
        color: var(--ink);
        font-family: "Plus Jakarta Sans", sans-serif;
        font-size: .9rem;
        text-align: right;
    }
    .live-score {
        display: inline-block;
        margin-top: .75rem;
        padding: .34rem .62rem;
        border: 1px solid rgba(30, 64, 175, .15);
        border-radius: 999px;
        background: #ecfdf5;
        color: #047857;
        font-family: "JetBrains Mono", monospace;
        font-size: .82rem;
        font-weight: 700;
    }
    .st-key-step-one-panel {
        margin-bottom: 1.1rem;
        padding: clamp(.9rem, 2vw, 1.5rem);
        border: 1px solid rgba(203, 213, 225, .68);
        border-radius: 28px;
        background: rgba(255, 255, 255, .78);
        box-shadow: 0 8px 30px rgba(15, 23, 42, .045);
        backdrop-filter: blur(18px);
    }
    [class*="st-key-skill-card-"] {
        padding: .7rem;
        border: 1px solid rgba(203, 213, 225, .62);
        border-radius: 19px;
        background: rgba(248, 250, 252, .86);
        box-shadow: none;
        transition: transform .3s var(--ease), background .3s var(--ease),
            border-color .3s var(--ease), box-shadow .3s var(--ease);
    }
    [class*="st-key-skill-card-"]:hover {
        border-color: rgba(15, 44, 140, .2);
        background: #fff;
        box-shadow: 0 10px 24px rgba(15, 23, 42, .07);
        transform: translateY(-2px);
    }
    .st-key-step-one-panel [class*="st-key-skill-card-"] {
        border-color: rgba(203, 213, 225, .55);
        border-radius: 19px;
        background: rgba(248, 250, 252, .86);
        box-shadow: none;
    }
    .st-key-step-one-panel [class*="st-key-skill-card-"]:hover {
        background: #fff;
        box-shadow: 0 10px 24px rgba(15, 23, 42, .07);
        transform: translateY(-2px);
    }
    .st-key-step-one-panel h2 {
        margin: 0;
        color: var(--ink);
        font-family: "Plus Jakarta Sans", sans-serif;
        font-size: 1.45rem;
        font-weight: 700;
        letter-spacing: -.03em;
    }
    .skill-card-head {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: .5rem;
        margin-bottom: .15rem;
        color: var(--ink);
        font-weight: 650;
    }
    .skill-name {
        display: inline-flex;
        align-items: center;
        gap: .55rem;
    }
    .rating-pill {
        flex: 0 0 auto;
        padding: .25rem .55rem;
        border: 1px solid rgba(15, 44, 140, .14);
        border-radius: 999px;
        background: #ecfdf5;
        color: #047857;
        font-family: "JetBrains Mono", monospace;
        font-size: .76rem;
        font-weight: 700;
        font-variant-numeric: tabular-nums;
    }
    .st-key-skill-card-programming { --skill-color: #6366f1; --skill-soft: #eef2ff; --track-hue: 62deg; }
    .st-key-skill-card-mathematics { --skill-color: #8b5cf6; --skill-soft: #f5f3ff; --track-hue: 90deg; }
    .st-key-skill-card-creativity { --skill-color: #f43f5e; --skill-soft: #fff1f2; --track-hue: 170deg; }
    .st-key-skill-card-communication { --skill-color: #0ea5e9; --skill-soft: #f0f9ff; --track-hue: 23deg; }
    .st-key-skill-card-logical-thinking { --skill-color: #10b981; --skill-soft: #ecfdf5; --track-hue: -16deg; }
    .st-key-skill-card-leadership { --skill-color: #f59e0b; --skill-soft: #fffbeb; --track-hue: 220deg; }
    [class*="st-key-skill-card-"] .skill-icon {
        display: grid;
        width: 1.85rem;
        height: 1.85rem;
        flex: 0 0 auto;
        place-items: center;
        border-radius: 9px;
        background: var(--skill-soft, #ecfdf5);
        color: var(--skill-color, #0f2c8c);
        font-size: 1rem;
        font-weight: 700;
    }
    [class*="st-key-skill-card-"] .rating-pill {
        border-color: color-mix(in srgb, var(--skill-color) 22%, white);
        background: var(--skill-soft);
        color: var(--skill-color);
    }
    [class*="st-key-skill-card-"]:focus-within {
        border-color: var(--skill-color);
        box-shadow: 0 0 0 4px color-mix(in srgb, var(--skill-color) 17%, transparent),
            0 10px 24px rgba(15, 23, 42, .07);
    }
    [data-testid="stSlider"] { padding: .35rem 0 .1rem; }
    [data-testid="stSlider"] [data-rac][data-orientation="horizontal"] > div > div:first-child {
        height: 8px !important;
        border-radius: 999px !important;
        filter: hue-rotate(var(--track-hue, -10deg)) saturate(1.38);
    }
    [data-testid="stSlider"] [data-rac][data-orientation="horizontal"] > div > div:nth-child(2) {
        width: 19px !important;
        height: 19px !important;
        border: 3px solid #fff !important;
        border-radius: 50%;
        background: var(--skill-color, var(--accent-bright)) !important;
        box-shadow: 0 0 0 2px color-mix(in srgb, var(--skill-color, #1e40af) 68%, white),
            0 3px 9px rgba(15, 23, 42, .2) !important;
        transition: box-shadow .2s var(--ease);
    }
    [data-testid="stSliderThumbValue"] { display: none; }
    [data-testid="stSliderTickBar"] { color: #64748b; font-size: .72rem; }
    .vector-pill {
        display: inline-flex;
        margin: .25rem 0 .2rem;
        padding: .6rem .9rem;
        border: 1px solid rgba(15, 44, 140, .18);
        border-radius: 12px;
        background: rgba(15, 23, 42, .94);
        color: #d1fae5;
        font-family: "JetBrains Mono", monospace;
        font-size: .82rem;
        box-shadow: 0 8px 20px rgba(15, 23, 42, .1);
    }
    .stTabs [role="tablist"] {
        position: sticky;
        top: 4.25rem;
        z-index: 20;
        justify-content: center;
        gap: .3rem;
        overflow-x: auto;
        padding: .42rem;
        border: 1px solid rgba(255, 255, 255, .72);
        border-radius: 17px;
        background: rgba(226, 232, 240, .72);
        box-shadow: 0 8px 24px rgba(15, 23, 42, .055);
        backdrop-filter: blur(18px);
    }
    .stTabs [role="tab"] {
        min-height: 2.65rem;
        padding: 0 .95rem;
        border-radius: 12px;
        color: var(--muted) !important;
        font-weight: 600;
        transition: color .25s var(--ease), background .25s var(--ease), box-shadow .25s var(--ease);
    }
    .stTabs [role="tab"] p { color: inherit !important; }
    .stTabs [role="tab"][aria-selected="true"] {
        position: relative;
        color: var(--ink) !important;
        background: #fff;
        box-shadow: 0 2px 6px rgba(15, 23, 42, .09);
    }
    .stTabs [role="tab"][aria-selected="true"]:after {
        content: "";
        position: absolute;
        right: 22%;
        bottom: 3px;
        left: 22%;
        height: 2px;
        border-radius: 99px;
        background: linear-gradient(90deg, #6366f1, #8b5cf6, #10b981);
    }
    .stTabs .react-aria-SelectionIndicator { display: none; }
    .stTabs [role="tab"]:hover {
        color: var(--ink) !important;
        background: rgba(255, 255, 255, .68);
    }
    [role="tabpanel"] {
        padding-top: .85rem;
        animation: rise-in .45s var(--ease) both;
    }
    .st-key-match-spotlight,
    .st-key-ranking-panel,
    .st-key-radar-panel,
    .st-key-gap-panel,
    .st-key-growth-controls,
    .st-key-growth-plan,
    .st-key-module-one,
    .st-key-module-two,
    .st-key-module-seven,
    .st-key-example-one,
    .st-key-example-two {
        height: 100%;
        padding: clamp(.9rem, 1.8vw, 1.3rem);
        border: 1px solid rgba(203, 213, 225, .68);
        border-radius: 25px;
        background: rgba(255, 255, 255, .8);
        box-shadow: 0 10px 30px rgba(15, 23, 42, .045);
        backdrop-filter: blur(18px);
        transition: transform .3s var(--ease), box-shadow .3s var(--ease),
            border-color .3s var(--ease);
    }
    .st-key-match-spotlight:hover,
    .st-key-ranking-panel:hover,
    .st-key-radar-panel:hover,
    .st-key-gap-panel:hover,
    .st-key-growth-controls:hover,
    .st-key-growth-plan:hover,
    .st-key-module-one:hover,
    .st-key-module-two:hover,
    .st-key-module-seven:hover,
    .st-key-example-one:hover,
    .st-key-example-two:hover {
        border-color: rgba(15, 44, 140, .22);
        box-shadow: 0 16px 38px rgba(15, 23, 42, .075);
        transform: translateY(-3px);
    }
    .st-key-match-spotlight {
        position: relative;
        overflow: hidden;
        border: 1px solid transparent;
        background:
            radial-gradient(ellipse at 0% 0%, rgba(209, 250, 229, .75), transparent 58%) padding-box,
            linear-gradient(145deg, rgba(255, 255, 255, .92), rgba(236, 253, 245, .76)) padding-box,
            linear-gradient(135deg, #6366f1, #8b5cf6 48%, #10b981) border-box;
    }
    .st-key-match-spotlight:after {
        content: "";
        position: absolute;
        right: -75px;
        bottom: -100px;
        width: 210px;
        height: 210px;
        border: 1px solid rgba(99, 102, 241, .16);
        border-radius: 50%;
        box-shadow: 0 0 0 25px rgba(99, 102, 241, .04);
        pointer-events: none;
    }
    .match-ring-wrap {
        display: grid;
        place-items: center;
        margin: .8rem auto 1rem;
    }
    .match-ring-svg {
        width: 172px;
        max-width: 100%;
        filter: drop-shadow(0 14px 22px rgba(99, 102, 241, .2));
    }
    .ring-track, .ring-progress {
        fill: none;
        stroke-width: 11px;
    }
    .ring-track { stroke: rgba(148, 163, 184, .2); }
    .ring-progress {
        stroke: url(#match-ring-gradient);
        stroke-linecap: round;
        animation: ring-draw 1.2s var(--ease) both;
    }
    .ring-score {
        fill: var(--ink);
        font-family: "JetBrains Mono", monospace;
        font-size: 18px;
        font-weight: 700;
        text-anchor: middle;
    }
    .ring-label {
        fill: #64748b;
        font-family: "Inter", sans-serif;
        font-size: 8px;
        font-weight: 700;
        letter-spacing: 1.2px;
        text-anchor: middle;
        text-transform: uppercase;
    }
    .spotlight-badge {
        display: inline-flex;
        margin: .25rem 0 .4rem;
        padding: .45rem .65rem;
        border: 1px solid rgba(30, 64, 175, .18);
        border-radius: 999px;
        background: rgba(236, 253, 245, .9);
        color: #047857;
        font-size: .78rem;
        font-weight: 650;
    }
    .st-key-formula-panel {
        margin: .65rem 0;
        padding: .5rem .75rem;
        border: 1px solid rgba(203, 213, 225, .68);
        border-radius: 18px;
        background: rgba(15, 23, 42, .025);
    }
    [class*="st-key-equation-box"] {
        margin: .5rem 0;
        padding: .45rem .75rem;
        border: 1px solid rgba(203, 213, 225, .75);
        border-radius: 14px;
        background: rgba(248, 250, 252, .9);
    }
    .module-badge {
        margin-bottom: .45rem;
        padding: .35rem .55rem;
        border: 1px solid rgba(15, 44, 140, .14);
        border-radius: 999px;
        background: #ecfdf5;
        color: #047857;
        font-family: "JetBrains Mono", monospace;
        font-size: .67rem;
        letter-spacing: .08em;
    }
    .tip-step {
        display: flex;
        align-items: flex-start;
        gap: .8rem;
        margin: .55rem 0;
        padding: .85rem;
        border: 1px solid rgba(203, 213, 225, .7);
        border-radius: 15px;
        background: rgba(248, 250, 252, .8);
        color: var(--ink);
        line-height: 1.55;
        transition: transform .25s var(--ease), border-color .25s var(--ease),
            box-shadow .25s var(--ease);
    }
    .tip-step:hover {
        transform: translateY(-2px);
        border-color: rgba(15, 44, 140, .2);
        box-shadow: 0 8px 20px rgba(15, 23, 42, .06);
    }
    .tip-number {
        display: grid;
        width: 1.65rem;
        height: 1.65rem;
        flex: 0 0 auto;
        place-items: center;
        border-radius: 9px;
        background: #d1fae5;
        color: #047857;
        font-family: "JetBrains Mono", monospace;
        font-size: .78rem;
        font-weight: 700;
    }
    .tip-step p { margin: 0; color: var(--muted); }
    .milestone-banner {
        display: flex;
        align-items: flex-start;
        gap: .65rem;
        margin: .7rem 0;
        padding: .85rem 1rem;
        border: 1px solid rgba(30, 64, 175, .18);
        border-radius: 15px;
        background: rgba(236, 253, 245, .92);
        color: #065f46;
        font-weight: 600;
        line-height: 1.5;
    }
    .milestone-banner .milestone-icon {
        display: grid;
        width: 1.5rem;
        height: 1.5rem;
        flex: 0 0 auto;
        place-items: center;
        border-radius: 50%;
        background: #d1fae5;
        color: #047857;
    }
    .gap-table-wrap, .basis-table-wrap {
        overflow-x: auto;
        border: 1px solid rgba(203, 213, 225, .7);
        border-radius: 16px;
        background: rgba(255, 255, 255, .72);
    }
    table.gap-table, table.basis-table {
        width: 100%;
        border-collapse: collapse;
        color: var(--ink);
        font-size: .88rem;
    }
    .gap-table th, .gap-table td,
    .basis-table th, .basis-table td {
        padding: .75rem .85rem;
        border-bottom: 1px solid rgba(226, 232, 240, .88);
        text-align: left;
        white-space: nowrap;
    }
    .gap-table th, .basis-table th {
        background: rgba(248, 250, 252, .88);
        color: #64748b;
        font-size: .72rem;
        font-weight: 700;
        letter-spacing: .07em;
        text-transform: uppercase;
    }
    .gap-table tbody tr:last-child td,
    .basis-table tbody tr:last-child td { border-bottom: 0; }
    .gap-table tbody tr, .basis-table tbody tr {
        transition: background .2s var(--ease);
    }
    .gap-table tbody tr:hover, .basis-table tbody tr:hover {
        background: rgba(241, 245, 249, .75);
    }
    .gap-status {
        display: inline-flex;
        padding: .24rem .55rem;
        border: 1px solid;
        border-radius: 999px;
        font-size: .72rem;
        font-weight: 650;
    }
    .gap-status.met {
        border-color: #bbf7d0;
        background: #ecfdf5;
        color: #047857;
    }
    .gap-status.improve {
        border-color: #fde68a;
        background: #fffbeb;
        color: #b45309;
    }
    .basis-tag {
        display: inline-block;
        padding: .22rem .48rem;
        border: 1px solid rgba(15, 44, 140, .16);
        border-radius: 8px;
        background: #ecfdf5;
        color: #047857;
        font-family: "JetBrains Mono", monospace;
        font-size: .76rem;
        font-weight: 600;
    }
    div.stButton > button, div.stDownloadButton > button {
        min-height: 2.8rem;
        padding: .55rem 1rem;
        border: 1px solid transparent !important;
        border-radius: 12px;
        background: linear-gradient(112deg, #0f2c8c 0%, #1e40af 100%) !important;
        color: #fff !important;
        font-weight: 600;
        transition: transform .25s var(--ease), box-shadow .25s var(--ease),
            background .25s var(--ease);
    }
    div.stButton > button p, div.stDownloadButton > button p {
        color: #fff !important;
    }
    div.stButton > button:hover, div.stDownloadButton > button:hover {
        transform: translateY(-2px) scale(1.015);
        box-shadow: 0 10px 24px rgba(99, 102, 241, .24),
            0 6px 16px rgba(16, 185, 129, .14);
    }
    div.stButton > button:active, div.stDownloadButton > button:active {
        transform: scale(.985);
    }
    div.stButton > button:focus-visible,
    div.stDownloadButton > button:focus-visible,
    .stTabs [role="tab"]:focus-visible,
    a:focus-visible {
        outline: 3px solid rgba(99, 102, 241, .42);
        outline-offset: 3px;
    }
    @keyframes rise-in {
        from { opacity: 0; translate: 0 12px; }
        to { opacity: 1; translate: 0 0; }
    }
    @keyframes float-card {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-8px); }
    }
    @keyframes badge-shimmer {
        0%, 100% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
    }
    @keyframes vector-pulse {
        0% { box-shadow: 0 0 0 rgba(16, 185, 129, 0); }
        45% { box-shadow: 0 0 24px rgba(16, 185, 129, .34); }
        100% { box-shadow: 0 8px 20px rgba(15, 23, 42, .1); }
    }
    @keyframes ring-draw {
        from { stroke-dashoffset: 427.26; }
    }
    @supports (animation-timeline: view()) {
        .st-key-match-spotlight,
        .st-key-ranking-panel,
        .st-key-radar-panel,
        .st-key-gap-panel,
        .st-key-growth-controls,
        .st-key-growth-plan,
        .st-key-module-one,
        .st-key-module-two,
        .st-key-module-seven,
        .st-key-example-one,
        .st-key-example-two,
        div[data-testid="stPlotlyChart"] {
            animation: rise-in linear both;
            animation-timeline: view();
            animation-range: entry 0% entry 28%;
        }
    }
    @media (max-width: 700px) {
        .block-container { padding: .15rem .85rem 2.5rem !important; }
        .st-key-site-nav { padding: .35rem .55rem; }
        .st-key-site-nav [data-testid="stHorizontalBlock"] { gap: .1rem; }
        .nav-brand { justify-content: center; }
        .nav-link-row { gap: .8rem; }
        .nav-link-row a { font-size: .77rem; }
        .st-key-hero-panel { border-radius: 22px; }
        .stTabs [role="tablist"] { top: 4.25rem; justify-content: flex-start; }
        .stTabs [role="tab"] { padding: 0 .7rem; white-space: nowrap; }
        .st-key-step-one-panel { border-radius: 22px; }
        .match-ring-svg { width: 148px; }
        .hero-cta-row { flex-wrap: wrap; }
        .hero-stats { gap: .35rem; }
        .hero-stat { padding: .55rem; }
        .gap-table th, .gap-table td,
        .basis-table th, .basis-table td { padding: .65rem .7rem; }
    }
    @media (max-width: 460px) {
        .hero-title { font-size: 2.1rem; }
        .live-vector { font-size: .78rem; }
        .st-key-site-nav { top: .35rem; }
        .stTabs [role="tablist"] { top: 5rem; }
        .nav-link-row { flex-wrap: wrap; }
        .st-key-hero-panel { padding: 1.2rem; }
        .st-key-match-spotlight,
        .st-key-ranking-panel,
        .st-key-radar-panel,
        .st-key-gap-panel,
        .st-key-growth-controls,
        .st-key-growth-plan,
        .st-key-module-one,
        .st-key-module-two,
        .st-key-module-seven,
        .st-key-example-one,
        .st-key-example-two { padding: 1rem; border-radius: 20px; }
    }
    @media (prefers-reduced-motion: reduce) {
        html { scroll-behavior: auto; }
        *, *::before, *::after {
            animation-duration: .01ms !important;
            animation-iteration-count: 1 !important;
            scroll-behavior: auto !important;
            transition-duration: .01ms !important;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

def reset():
    for name, value in zip(SKILLS, DEFAULTS):
        st.session_state[name] = value


def launch_calculator():
    st.session_state["career-discovery-tabs"] = "↗ Growth planner"


for name, value in zip(SKILLS, DEFAULTS):
    st.session_state.setdefault(name, value)

student = [st.session_state[name] for name in SKILLS]
ranking = cm.rank_careers(student, CAREERS)
best, best_score = ranking[0]

with st.container(key="site-nav"):
    nav_brand, nav_links, nav_action = st.columns([1.15, 2, .9], gap="small")
    with nav_brand:
        st.markdown(
            """
            <div class="nav-brand">
              <span class="brand-mark">
                <svg width="22" height="22" viewBox="0 0 24 24" fill="none" aria-hidden="true">
                  <path d="M12 3.5 20 8v8l-8 4.5L4 16V8l8-4.5Z" stroke="white" stroke-width="1.7"/>
                  <path d="m8 14 2.2-4 2.1 4 1.7-3" stroke="white" stroke-width="1.7"
                    stroke-linecap="round" stroke-linejoin="round"/>
                </svg>
              </span>
              <span>SkillVector AI</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with nav_links:
        skills_link, matches_link, growth_link = st.columns([1, 1.25, 1], gap="small")
        with skills_link:
            st.markdown('<div class="nav-link-row"><a href="#skill-studio">Skill studio</a></div>',
                        unsafe_allow_html=True)
        with matches_link:
            st.markdown('<div class="nav-link-row"><a href="#career-tabs">Career matches</a></div>',
                        unsafe_allow_html=True)
        with growth_link:
            with st.container(key="nav-growth"):
                st.button(
                    "Growth plan ↗",
                    key="nav-growth-tab",
                    on_click=launch_calculator,
                    width="stretch",
                )
    with nav_action:
        with st.container(key="nav-launch"):
            st.button(
                "Launch Calculator ↗",
                key="nav-launch-calculator",
                on_click=launch_calculator,
                width="stretch",
            )

with st.container(key="hero-panel"):
    hero_intro, hero_summary = st.columns([1.25, .9], gap="large")
    with hero_intro:
        st.markdown(
            """
            <div class="hero-badge">CAREER DISCOVERY · SIX SKILLS · YOUR NEXT MOVE</div>
            <div class="hero-title">Find a career that fits <span>you.</span></div>
            <p class="hero-copy">
              Explore your strongest career matches, spot the skills to grow, and turn your
              next step into a clear plan.
            </p>
            """,
            unsafe_allow_html=True,
        )
        cta_primary, cta_secondary = st.columns([1, 1], gap="small")
        with cta_primary:
            st.button(
                "Launch Calculator",
                key="hero-launch-calculator",
                on_click=launch_calculator,
                width="stretch",
            )
        with cta_secondary:
            st.markdown(
                '<a class="hero-secondary" href="#career-tabs">Explore matches&nbsp; →</a>',
                unsafe_allow_html=True,
            )
        st.markdown(
            f"""
            <div class="hero-stats">
              <div class="hero-stat"><strong>{len(SKILLS):02d}</strong><span>skill dimensions</span></div>
              <div class="hero-stat"><strong>{len(CAREERS):02d}</strong><span>career profiles</span></div>
              <div class="hero-stat"><strong>LIVE</strong><span>match recalculation</span></div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with hero_summary:
        with st.container(key="live-summary"):
            st.markdown(
                f"""
                <div class="live-label">✦ &nbsp; Live vector summary</div>
                <div class="live-vector">S = {tuple(student)}</div>
                <div class="live-match">
                  <span>Top match preview</span>
                  <strong>{escape(best)}</strong>
                </div>
                <div class="live-score">{best_score:.2f}% match</div>
                """,
                unsafe_allow_html=True,
            )
        with st.container(key="hero-preview"):
            preview_radar = go.Figure(go.Scatterpolar(
                r=student + student[:1],
                theta=["Prog.", "Math", "Create", "Comms.", "Logic", "Lead", "Prog."],
                customdata=SKILLS + SKILLS[:1],
                fill="toself",
                name="Your skills",
                line={"color": "#6366f1", "width": 3},
                fillcolor="rgba(99, 102, 241, .18)",
                marker={"color": "#10b981", "size": 6},
                hovertemplate="%{customdata}: %{r}/10<extra></extra>",
            ))
            preview_radar.update_layout(
                polar={
                    "bgcolor": "rgba(255,255,255,0)",
                    "radialaxis": {
                        "range": [0, cm.MAX_RATING],
                        "showticklabels": False,
                        "gridcolor": "rgba(148, 163, 184, .2)",
                        "linecolor": "rgba(148, 163, 184, .16)",
                    },
                    "angularaxis": {"gridcolor": "rgba(148, 163, 184, .12)"},
                },
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font={"color": "#475569", "family": "Inter, sans-serif", "size": 9},
                showlegend=False,
                margin={"l": 46, "r": 46, "t": 18, "b": 36},
                height=210,
            )
            st.plotly_chart(
                preview_radar,
                width="stretch",
                config={"displayModeBar": False, "responsive": True},
                key="hero-radar-preview",
            )
            preview_skills = sorted(
                zip(SKILLS, student), key=lambda item: item[1], reverse=True
            )[:3]
            skill_pills = "".join(
                f'<span class="hero-skill-pill">{SKILL_ICONS[name]} {escape(name)}'
                f'<b>{value}</b></span>'
                for name, value in preview_skills
            )
            st.markdown(
                f'<div class="hero-skill-pills">{skill_pills}</div>',
                unsafe_allow_html=True,
            )

st.markdown('<div id="skill-studio" class="section-anchor"></div>', unsafe_allow_html=True)
with st.container(border=True, key="step-one-panel"):
    step_title, reset_action = st.columns([5, 1])
    with step_title:
        st.header("Step 1: Enter your skill ratings")
        st.caption("Rate yourself from 0 to 10. You can adjust these any time.")
    with reset_action:
        st.write("")
        st.button("Reset ratings", on_click=reset, width="stretch")

    rating_columns = st.columns(3, gap="medium")
    student = []
    for index, name in enumerate(SKILLS):
        key_name = name.lower().replace(" ", "-")
        with rating_columns[index % 3]:
            with st.container(border=True, key=f"skill-card-{key_name}"):
                st.markdown(
                    f'<div class="skill-card-head"><span class="skill-name">'
                    f'<span class="skill-icon">{SKILL_ICONS[name]}</span>{escape(name)}</span>'
                    f'<span class="rating-pill">{st.session_state[name]} / 10</span></div>',
                    unsafe_allow_html=True,
                )
                student.append(st.slider(
                    name, 0, cm.MAX_RATING, key=name, label_visibility="collapsed"
                ))

st.markdown(f'<div class="vector-pill">Your skill vector · S = {tuple(student)}</div>',
            unsafe_allow_html=True)
st.write("")

ranking = cm.rank_careers(student, CAREERS)
best, best_score = ranking[0]
st.markdown('<div id="career-tabs" class="section-anchor"></div>', unsafe_allow_html=True)
overview_tab, analysis_tab, growth_tab, math_tab = st.tabs(
    ["✦ Career matches", "◉ Skill analysis", "↗ Growth planner", "∑ How it works"],
    key="career-discovery-tabs",
    on_change="rerun",
)

with overview_tab:
    st.header("Step 2: Career recommendations")
    st.caption("Your scores compare your skill vector with each illustrative career profile.")
    spotlight_column, ranking_column = st.columns([4, 8], gap="large")
    with spotlight_column:
        with st.container(border=True, key="match-spotlight"):
            circumference = 427.26
            remaining_arc = circumference * (1 - best_score / 100)
            st.markdown(
                f"""
                <div class="card-eyebrow">✦ &nbsp; Best-fit career</div>
                <div class="match-ring-wrap">
                  <svg class="match-ring-svg" viewBox="0 0 172 172"
                    role="img" aria-label="Match score {best_score:.2f}%">
                    <defs>
                      <linearGradient id="match-ring-gradient" x1="0%" y1="0%"
                        x2="100%" y2="100%">
                        <stop offset="0%" stop-color="#6366f1"/>
                        <stop offset="52%" stop-color="#8b5cf6"/>
                        <stop offset="100%" stop-color="#10b981"/>
                      </linearGradient>
                    </defs>
                    <circle class="ring-track" cx="86" cy="86" r="68"/>
                    <circle class="ring-progress" cx="86" cy="86" r="68"
                      stroke-dasharray="{circumference}"
                      stroke-dashoffset="{remaining_arc:.2f}"
                      transform="rotate(-90 86 86)"/>
                    <text class="ring-score" x="86" y="83">{best_score:.2f}%</text>
                    <text class="ring-label" x="86" y="101">MATCH SCORE</text>
                  </svg>
                </div>
                <div class="spotlight-badge">#1 · Strongest Match: {escape(best)}</div>
                """,
                unsafe_allow_html=True,
            )
            st.metric(f"Your strongest match · {best}", f"{best_score:.2f}%")
    with ranking_column:
        with st.container(border=True, key="ranking-panel"):
            st.markdown('<div class="card-eyebrow">Career fit ranking</div>',
                        unsafe_allow_html=True)
            fig = go.Figure(go.Bar(
                x=[score for _, score in ranking],
                y=[name for name, _ in ranking],
                orientation="h",
                text=[f"{score:.2f}%" for _, score in ranking],
                textposition="outside",
                cliponaxis=False,
                marker={
                    "color": [score for _, score in ranking],
                    "colorscale": [
                        [0, "#6366f1"],
                        [.38, "#8b5cf6"],
                        [.7, "#f43f5e"],
                        [1, "#10b981"],
                    ],
                    "cmin": 0,
                    "cmax": 100,
                    "showscale": False,
                    "cornerradius": 12,
                },
                hovertemplate="%{y}: %{x:.2f}%<extra></extra>",
            ))
            fig.update_layout(
                yaxis_autorange="reversed",
                xaxis_range=[0, 110],
                xaxis_tickvals=[0, 20, 40, 60, 80, 100],
                xaxis_ticktext=["0%", "20%", "40%", "60%", "80%", "100%"],
                xaxis_title="Match score",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font={"color": "#475569", "family": "Inter, sans-serif"},
                margin={"l": 10, "r": 52, "t": 10, "b": 42},
                height=390,
                bargap=.32,
                transition={"duration": 550, "easing": "cubic-in-out"},
            )
            st.plotly_chart(fig, width="stretch")
    st.caption("Career profiles are illustrative examples, not validated predictions.")

with analysis_tab:
    radar_column, gaps_column = st.columns([1, 1])
    with radar_column:
        with st.container(border=True, key="radar-panel"):
            st.header("Step 3: Skill comparison")
            career = st.selectbox("Choose a career to compare", [name for name, _ in ranking])
            target = CAREERS[career]
            radar = go.Figure()
            for label, vec in (("Your skills", student), (career, target)):
                color = "#6366f1" if label == "Your skills" else "#10b981"
                fill = "rgba(99, 102, 241, .19)" if label == "Your skills" else "rgba(16, 185, 129, .14)"
                radar.add_trace(go.Scatterpolar(
                    r=vec + vec[:1],
                    theta=SKILLS + SKILLS[:1],
                    fill="toself",
                    name=label,
                    line={"color": color, "width": 2.5},
                    fillcolor=fill,
                    marker={"color": color, "size": 5},
                ))
            radar.update_layout(
                polar={"radialaxis": {"range": [0, cm.MAX_RATING]}},
                paper_bgcolor="rgba(0,0,0,0)",
                font={"color": "#475569", "family": "Inter, sans-serif"},
                legend={"orientation": "h", "y": -0.15},
                margin={"l": 30, "r": 30, "t": 30, "b": 45},
                height=420,
            )
            st.plotly_chart(radar, width="stretch")

    with gaps_column:
        with st.container(border=True, key="gap-panel"):
            st.header("Step 4: Skill gap analysis")
            st.caption("A positive gap is a skill to focus on for this profile.")
            gap_rows = []
            for name, have, need, gap in zip(
                SKILLS, student, target, cm.skill_gaps(student, target)
            ):
                status = f"Improve by {gap}" if gap else "Target met"
                status_class = "improve" if gap else "met"
                gap_rows.append(
                    f"<tr><td>{escape(name)}</td><td>{have}</td><td>{need}</td>"
                    f'<td><span class="gap-status {status_class}">{status}</span></td></tr>'
                )
            st.markdown(
                '<div class="gap-table-wrap"><table class="gap-table">'
                "<thead><tr><th>Skill</th><th>You</th><th>Career</th><th>Result</th></tr></thead>"
                f"<tbody>{''.join(gap_rows)}</tbody></table></div>",
                unsafe_allow_html=True,
            )

    report = ["# CareerMatch report", "", f"Skill vector: S = {tuple(student)}", "", "## Ranking"]
    report += [f"{i}. {name}: {score:.2f}%" for i, (name, score) in enumerate(ranking, 1)]
    report += ["", f"## Skill gaps for {career}"]
    report += [
        f"- {name}: {f'improve by {gap}' if gap else 'target met'}"
        for name, gap in zip(SKILLS, cm.skill_gaps(student, target))
    ]
    report += ["", "Career profiles are illustrative, not validated predictions."]
    st.download_button("Download your report", "\n".join(report), "careermatch_report.md")

with growth_tab:
    st.markdown('<div id="growth-planner" class="section-anchor"></div>',
                unsafe_allow_html=True)
    st.header("Step 5: Skill improvement calculator")
    st.write("See whether improving one skill can reach your desired match.")
    controls_column, plan_column = st.columns([1, 1], gap="large")
    with controls_column:
        with st.container(border=True, key="growth-controls"):
            st.markdown('<div class="card-eyebrow">Plan your next move</div>',
                        unsafe_allow_html=True)
            selected_career = st.selectbox(
                "Career for your growth plan",
                [name for name, _ in ranking],
                key="growth_career",
            )
            st.write(f"Career: **{selected_career}**")
            skill = st.selectbox("Skill to improve", SKILLS)
            desired = st.slider("Desired match", 50, 100, 95, key="want")

    target = CAREERS[selected_career]
    index = SKILLS.index(skill)
    result = cm.solve_improvement(student, target, index, desired)

    with plan_column:
        with st.container(border=True, key="growth-plan"):
            st.markdown('<div class="card-eyebrow">Your action plan</div>',
                        unsafe_allow_html=True)
            st.subheader(f"How to improve {skill}")
            st.caption(
                f"Your rating: {student[index]}/10 · "
                f"{selected_career} profile: {target[index]}/10 "
                "(illustrative reference)"
            )
            if student[index] < target[index]:
                milestone = min(student[index] + 1, target[index])
                st.info(f"Suggested first milestone: build from {student[index]}/10 to {milestone}/10.")
            else:
                st.info("You meet or exceed this profile's rating for this skill; focus on practice and feedback.")
            for number, tip in enumerate(IMPROVEMENT_TIPS[skill], 1):
                st.markdown(
                    f'<div class="tip-step"><span class="tip-number">{number}</span>'
                    f"<p>{escape(tip)}</p></div>",
                    unsafe_allow_html=True,
                )

            with st.container(border=True, key="formula-panel"):
                st.markdown('<div class="card-eyebrow">Match calculation</div>',
                            unsafe_allow_html=True)
                st.write(f"Current match: **{cm.match_percent(student, target):.2f}%**")
                st.latex(rf"({result['g']} - x)^2 + {result['rest']} = {result['limit']:.3f}")
                st.latex(
                    rf"x^2 + ({result['b']})x + ({result['c']:.3f}) = 0,"
                    rf" \quad \Delta = {result['discriminant']:.3f}"
                )
                if result["roots"]:
                    low, high = result["roots"]
                    st.latex(rf"\alpha = {low:.3f}, \; \beta = {high:.3f}")
                    st.latex(
                        rf"\alpha+\beta = {low + high:.3f} = -b,"
                        rf" \quad \alpha\beta = {low * high:.3f} = c"
                    )

            if result["status"] == "already_met":
                st.success("You already meet this target.")
            elif result["status"] == "ok":
                st.success(
                    f"Improve {skill} by {result['x']:.2f} points "
                    f"(from {student[index]} to {student[index] + result['x']:.2f})."
                )
                if result["whole_rating"] is not None:
                    st.info(f"On the whole-number scale, aim for {result['whole_rating']}/10.")
                else:
                    st.warning("No whole-number rating of this skill reaches the target.")
            else:
                reason = (
                    "The discriminant is negative, so there are no real roots."
                    if result["status"] == "no_real_roots"
                    else "The roots fall outside the possible ratings."
                )
                st.error(f"{reason} Improving {skill} alone cannot reach {desired}%.")

            if result["status"] in ("no_real_roots", "out_of_range"):
                plan = cm.improvement_plan(student, target, desired)
                if plan:
                    st.write("**A plan using several skills:**")
                    for name, have, goal in zip(SKILLS, student, plan):
                        if goal > have:
                            st.write(f"- {name}: {have} → {goal}")
                    st.write(f"New match: {cm.match_percent(plan, target):.2f}%")
                else:
                    st.write(
                        "Raising skills cannot reach this target: ratings above the career "
                        "profile also count as distance."
                    )

with math_tab:
    st.header("The maths behind your matches")
    module_one_column, module_two_column = st.columns([1, 1], gap="large")
    with module_one_column:
        with st.container(border=True, key="module-one"):
            st.markdown('<div class="module-badge">MODULE 01</div>',
                        unsafe_allow_html=True)
            st.subheader("Module 1: scalars and vectors")
            st.write("Each rating is a scalar. Together, the six ratings form your skill vector.")
            with st.container(border=True, key="equation-box-vector"):
                st.latex(f"S = {tuple(student)}")
            with st.container(border=True, key="equation-box-distance"):
                st.latex(r"d=\sqrt{\sum_{i=1}^{6}(S_i-C_i)^2}")
            with st.container(border=True, key="equation-box-match"):
                st.latex(r"M=\left(1-\frac{d}{10\sqrt6}\right)\times100")
    with module_two_column:
        with st.container(border=True, key="module-two"):
            st.markdown('<div class="module-badge">MODULE 02</div>',
                        unsafe_allow_html=True)
            st.subheader("Module 2: basis, dimension, linear combination")
            with st.container(border=True, key="equation-box-combination"):
                st.latex("S = " + " + ".join(
                    f"{value}e_{i}" for i, value in enumerate(student, 1)
                ))
            st.write(
                "The six standard basis vectors are linearly independent and span ℝ⁶, so the "
                "dimension is 6. Ratings are values from 0 to 10 inside that space."
            )
            basis_rows = []
            for index, (name, vector) in enumerate(
                zip(SKILLS, cm.basis(len(SKILLS))), 1
            ):
                basis_rows.append(
                    f'<tr><td><span class="basis-tag">e{index}</span></td>'
                    f"<td>{escape(name)}</td><td><code>{tuple(vector)}</code></td></tr>"
                )
            st.markdown(
                '<div class="basis-table-wrap"><table class="basis-table">'
                "<thead><tr><th>Basis vector</th><th>Skill</th><th>Components</th></tr></thead>"
                f"<tbody>{''.join(basis_rows)}</tbody></table></div>",
                unsafe_allow_html=True,
            )

    with st.container(border=True, key="module-seven"):
        st.markdown('<div class="module-badge">MODULE 07</div>',
                    unsafe_allow_html=True)
        st.subheader("Module 7: theory of equations")
        st.write(
            "Improving one skill by x gives a quadratic equation. Its roots mark the "
            "improvements that reach the target, and Vieta's formulas link roots to coefficients."
        )
        with st.container(border=True, key="equation-box-improvement"):
            st.latex(
                r"(g-x)^2+R=D \quad\Longrightarrow\quad "
                r"x^2-2gx+(g^2+R-D)=0"
            )

    st.subheader("Worked examples")
    example_one, example_two = st.columns([1, 1], gap="large")
    with example_one:
        with st.container(border=True, key="example-one"):
            st.markdown('<div class="module-badge">MODULE 01 · EXAMPLE</div>',
                        unsafe_allow_html=True)
            st.write("**Module 1: distance to Data Scientist**")
            with st.container(border=True, key="equation-box-example-distance"):
                st.latex(r"S=(8,9,6,7,8,5), \quad C=(8,10,5,5,10,4)")
            with st.container(border=True, key="equation-box-example-distance-solve"):
                st.latex(r"d=\sqrt{0+1+1+4+4+1}=\sqrt{11}=3.317")
            with st.container(border=True, key="equation-box-example-match"):
                st.latex(
                    r"M=\left(1-\frac{3.317}{10\sqrt6}\right)\times100=86.46\%"
                )
    with example_two:
        with st.container(border=True, key="example-two"):
            st.markdown('<div class="module-badge">MODULE 07 · EXAMPLE</div>',
                        unsafe_allow_html=True)
            st.write(
                "**Module 7: improving Mathematics from 6 for a 90% match** "
                "(target rating 10, other squared differences 5)"
            )
            with st.container(border=True, key="equation-box-example-improvement"):
                st.latex(
                    r"(4-x)^2+5=6 \;\Rightarrow\; x^2-8x+15=0"
                    r" \;\Rightarrow\; (x-3)(x-5)=0"
                )
            with st.container(border=True, key="equation-box-example-vieta"):
                st.latex(r"\alpha+\beta=8, \quad \alpha\beta=15")
            st.write("x = 5 would give a rating of 11, so x = 3: improve from 6 to 9.")


st.components.v1.html(
    """
    <script>
    (function () {
        const doc = window.parent.document;
        const win = window.parent;

        function easeInOutCubic(t) {
            return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
        }

        function getScrollContainer() {
            const candidates = [
                doc.querySelector('[data-testid="stAppViewContainer"]'),
                doc.querySelector('[data-testid="stMain"]'),
                doc.querySelector("section.main"),
                doc.scrollingElement,
                doc.documentElement
            ];
            for (const el of candidates) {
                if (el && el.scrollHeight > el.clientHeight + 10) {
                    return el;
                }
            }
            return doc.scrollingElement || doc.documentElement;
        }

        function smoothScrollTo(target, duration, onDone) {
            const container = getScrollContainer();
            const isRoot = container === doc.documentElement || container === doc.body || container === doc.scrollingElement;
            const startY = isRoot ? (win.scrollY || container.scrollTop || 0) : container.scrollTop;
            const containerTop = isRoot ? 0 : container.getBoundingClientRect().top;
            const targetTop = target.getBoundingClientRect().top - containerTop + startY - 96;
            const diff = Math.max(0, targetTop) - startY;
            let startTime = null;

            function step(ts) {
                if (!startTime) startTime = ts;
                const elapsed = ts - startTime;
                const progress = Math.min(elapsed / duration, 1);
                const nextY = startY + diff * easeInOutCubic(progress);
                if (isRoot) {
                    win.scrollTo(0, nextY);
                } else {
                    container.scrollTop = nextY;
                }
                if (progress < 1) {
                    win.requestAnimationFrame(step);
                } else if (onDone) {
                    onDone();
                }
            }
            win.requestAnimationFrame(step);
        }

        if (!doc._cmScrollBound) {
            doc._cmScrollBound = true;
            doc.addEventListener("click", function (e) {
                const link = e.target.closest('a[href^="#"]');
                if (!link) return;
                const id = link.getAttribute("href").slice(1);
                if (!id) return;
                const target = doc.getElementById(id);
                if (!target) return;
                e.preventDefault();
                smoothScrollTo(target, 650, function () {
                    const card = target.closest('[data-testid="stVerticalBlockBorderWrapper"]') || target;
                    card.classList.remove("section-arrived");
                    void card.offsetWidth;
                    card.classList.add("section-arrived");
                });
            }, true);
        }

        const revealSelectors = [
            ".st-key-skill-studio",
            ".st-key-career-tabs",
            ".st-key-growth-planner"
        ];
        const observer = new win.IntersectionObserver(function (entries) {
            entries.forEach(function (entry) {
                if (entry.isIntersecting) {
                    entry.target.classList.add("is-visible");
                }
            });
        }, { threshold: 0.08 });

        revealSelectors.forEach(function (sel) {
            doc.querySelectorAll(sel).forEach(function (el) {
                if (!el.classList.contains("scroll-reveal")) {
                    el.classList.add("scroll-reveal");
                }
                observer.observe(el);
            });
        });
    })();
    </script>
    """,
    height=0,
)
