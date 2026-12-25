CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
:root {--ink:#f9eef2;--muted:#c5aeb7;--rose:#f2a9c0;--pink:#f7cddd;--berry:#bd536f;--wine:#74283c;--line:rgba(247,205,221,.14);}
.stApp {background:radial-gradient(ellipse at 94% 0%,rgba(116,40,60,.62) 0%,transparent 38%),radial-gradient(ellipse at 5% 44%,rgba(101,45,63,.25) 0%,transparent 42%),linear-gradient(145deg,#191319 0%,#21171d 52%,#170f15 100%);color:var(--ink);font-family:'DM Sans',sans-serif;}
h1,h2,h3 {font-family:'Manrope',sans-serif!important;letter-spacing:-.045em;color:#fff4f7;} h1 {font-weight:800!important;}
.block-container {max-width:1360px;padding-top:2.15rem;padding-bottom:3rem;}
[data-testid="stSidebar"] {background:linear-gradient(180deg,#24171e 0%,#1b1419 100%);border-right:1px solid var(--line);}
[data-testid="stSidebar"] h3 {color:var(--pink)!important;font-size:1.02rem!important;letter-spacing:-.02em;}
[data-testid="stMetric"] {background:linear-gradient(145deg,rgba(73,39,53,.86),rgba(37,25,32,.92));border:1px solid rgba(247,205,221,.17);padding:17px 19px;border-radius:18px;box-shadow:0 12px 30px rgba(7,4,7,.14);}
[data-testid="stMetricLabel"] {color:#d9bdc8!important;font-size:.78rem!important;letter-spacing:.035em;}
[data-testid="stMetricValue"] {color:#ffe8f0!important;font-family:'Manrope',sans-serif;}
div[data-testid="stFileUploader"] {background:linear-gradient(145deg,rgba(77,40,56,.42),rgba(35,24,31,.64));padding:15px;border-radius:20px;border:1px dashed rgba(242,169,192,.65);}
div[data-testid="stFileUploader"] section {border:0!important;background:transparent!important;}
div[data-testid="stFileUploader"] button {border:1px solid rgba(247,205,221,.3)!important;color:var(--pink)!important;background:rgba(116,40,60,.25)!important;border-radius:11px!important;}
.eyebrow {color:var(--rose);text-transform:uppercase;letter-spacing:.17em;font-size:.71rem;font-weight:700;}
.hero {padding:17px 22px 19px;margin:17px 0 22px;border:1px solid var(--line);border-radius:24px;background:linear-gradient(112deg,rgba(69,37,51,.66),rgba(36,26,33,.50) 58%,rgba(116,40,60,.23));box-shadow:0 18px 42px rgba(6,4,6,.16);}
.hero-row {display:flex;align-items:center;gap:17px;}
.brand-mark {display:grid;place-items:center;flex:none;width:54px;height:54px;border-radius:17px;color:#341922;font:800 1rem 'Manrope',sans-serif;background:linear-gradient(145deg,#ffe7ef,#e990ad);box-shadow:0 8px 25px rgba(219,120,151,.24);letter-spacing:-.06em;}
.hero h1 {font-size:2.28rem;margin:2px 0 0!important;}
.hero p {margin:5px 0 0!important;color:#d5bdc7;font-size:.95rem;}
.hero-meta {margin-left:auto;padding:9px 12px;border:1px solid rgba(247,205,221,.15);border-radius:12px;color:#dfc5cf;font-size:.72rem;letter-spacing:.04em;background:rgba(25,17,22,.28);}
.section-kicker {color:var(--rose);font-size:.69rem;text-transform:uppercase;letter-spacing:.16em;font-weight:700;margin:7px 0 8px;}
.subtle {color:var(--muted);}
button[kind="primary"] {background:linear-gradient(135deg,#f6c4d5,#e891ac)!important;color:#381b26!important;border:0!important;border-radius:12px!important;font-weight:700!important;box-shadow:0 7px 20px rgba(206,104,137,.2);}
button[kind="primary"]:hover {background:linear-gradient(135deg,#ffe1eb,#f0a9c0)!important;box-shadow:0 9px 25px rgba(206,104,137,.3);}
div[data-testid="stDownloadButton"] button {border-radius:12px;border-color:rgba(247,205,221,.28);color:#f5cad8;background:rgba(84,42,59,.32);}
div[data-testid="stExpander"] {border:1px solid var(--line);border-radius:15px;background:rgba(36,25,32,.48);}
[data-testid="stAlert"] {border-radius:15px;}
[data-testid="stPlotlyChart"] {border:1px solid rgba(247,205,221,.11);border-radius:18px;background:rgba(34,24,31,.35);padding:5px 7px;}
[data-testid="stCaptionContainer"] {color:#bda8b1;} hr {border-color:rgba(247,205,221,.12);}
</style>"""
