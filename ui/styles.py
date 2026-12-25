CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,520;9..144,640&family=Outfit:wght@400;500;560;640;720&display=swap');

:root {
  --ink: #fff7f8;
  --muted: #e4cdd6;
  --faint: #c9aeb8;
  --blush: #f6c9d8;
  --rose: #f0b4c6;
  --cranberry: #c45373;
  --wine: #8d3048;
  --burgundy: #4a2030;
  --deep: #160e13;
  --line: rgba(246, 201, 216, 0.18);
  --line-strong: rgba(246, 201, 216, 0.34);
  --surface: rgba(52, 24, 36, 0.62);
  --shadow: 0 18px 40px rgba(8, 3, 6, 0.22);
}

html, body, .stApp, [data-testid="stAppViewContainer"] {
  color: var(--ink);
  font-family: "Outfit", "Avenir Next", "Segoe UI", sans-serif;
}

.stApp {
  background:
    radial-gradient(ellipse at 100% -10%, rgba(141, 48, 72, 0.46) 0%, transparent 42%),
    radial-gradient(ellipse at -8% 36%, rgba(196, 83, 115, 0.16) 0%, transparent 36%),
    linear-gradient(165deg, #1c1218 0%, #140e13 48%, #10090d 100%);
}

[data-testid="stHeader"] {
  background: rgba(16, 9, 13, 0.55);
  backdrop-filter: blur(10px);
}

[data-testid="stDecoration"] {
  height: 2px;
  background: linear-gradient(90deg, transparent, #f6c9d8 18%, #c45373 52%, #6e2438 82%, transparent);
}

.block-container {
  max-width: 1180px;
  padding-top: 2.4rem;
  padding-bottom: 3.4rem;
}

h1, h2, h3, p, label, span { letter-spacing: 0; }

.lb-hero {
  display: grid;
  grid-template-columns: minmax(0, 1fr) auto;
  gap: 18px 28px;
  align-items: start;
  margin: 0 0 8px;
  padding: 22px 24px 18px;
  border: 1px solid var(--line);
  border-radius: 24px;
  background:
    linear-gradient(115deg, rgba(86, 36, 52, 0.72) 0%, rgba(34, 18, 26, 0.55) 58%, rgba(141, 48, 72, 0.22) 100%);
  box-shadow: var(--shadow);
}

.lb-hero-main { display: flex; gap: 16px; min-width: 0; }

.lb-mark {
  display: grid;
  place-items: center;
  flex: none;
  width: 58px;
  height: 58px;
  border-radius: 18px;
  color: #3a1824;
  background: linear-gradient(145deg, #fff1f5 0%, #f0b4c6 58%, #d36b88 100%);
  box-shadow: 0 10px 24px rgba(196, 83, 115, 0.24);
  font-family: "Fraunces", Georgia, serif;
  font-weight: 640;
  font-size: 1.15rem;
  letter-spacing: -0.04em;
}

.lb-eyebrow, .lb-kicker, .lb-panel-label span, .lb-section-index {
  color: var(--rose);
  font-size: 0.72rem;
  font-weight: 640;
  letter-spacing: 0.14em;
  text-transform: uppercase;
}

.lb-eyebrow { margin: 2px 0 0; }

.lb-hero h1 {
  margin: 2px 0 0 !important;
  color: var(--ink) !important;
  font-family: "Fraunces", Georgia, serif !important;
  font-weight: 560 !important;
  font-size: clamp(2.4rem, 4vw, 3.35rem) !important;
  line-height: 0.92 !important;
  letter-spacing: -0.045em !important;
}

.lb-lede, .lb-section-note, .lb-footnote {
  color: var(--muted);
  font-size: 0.98rem;
  line-height: 1.45;
}

.lb-lede { margin: 8px 0 0 !important; max-width: 38rem; }

.lb-pills {
  display: flex;
  flex-wrap: wrap;
  justify-content: flex-end;
  gap: 8px;
  max-width: 250px;
  margin-top: 4px;
}

.lb-pills span, .lb-setting-pills span, .lb-context span {
  display: inline-flex;
  align-items: center;
  border: 1px solid var(--line-strong);
  border-radius: 999px;
  padding: 5px 10px;
  color: #f8e3ea;
  background: rgba(22, 10, 16, 0.28);
  font-size: 0.7rem;
  font-weight: 640;
  letter-spacing: 0.11em;
  text-transform: uppercase;
}

.lb-spec {
  grid-column: 1 / -1;
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 8px;
  list-style: none;
  margin: 2px 0 0;
  padding: 12px 0 0;
  border-top: 1px solid var(--line);
}

.lb-spec li {
  display: flex;
  gap: 8px;
  align-items: baseline;
  min-width: 0;
  color: var(--muted);
  font-size: 0.84rem;
}

.lb-spec li span {
  color: var(--blush);
  font-size: 0.68rem;
  font-weight: 640;
  letter-spacing: 0.08em;
}

.lb-section {
  display: flex;
  gap: 12px;
  align-items: flex-start;
  margin: 1.45rem 0 0.7rem;
}

.lb-section-index {
  flex: none;
  margin-top: 3px;
  padding: 4px 8px;
  border: 1px solid var(--line-strong);
  border-radius: 999px;
  background: rgba(22, 10, 16, 0.28);
}

.lb-section h2, .lb-empty h2 {
  margin: 0 !important;
  color: var(--ink) !important;
  font-family: "Outfit", sans-serif !important;
  font-size: 1.28rem !important;
  font-weight: 640 !important;
  letter-spacing: -0.03em !important;
  line-height: 1.2 !important;
}

.lb-section-note { margin: 4px 0 0 !important; font-size: 0.9rem; }

.lb-panel-label {
  display: flex;
  gap: 8px;
  align-items: baseline;
  margin: 2px 0 10px;
  color: var(--ink);
  font-size: 0.95rem;
  font-weight: 640;
}

.lb-setting-pills { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 10px; }

.lb-metrics {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 12px;
  margin: 4px 0 12px;
}

.lb-metric {
  min-height: 112px;
  padding: 14px 15px 13px;
  border: 1px solid var(--line);
  border-radius: 18px;
  background: linear-gradient(165deg, rgba(92, 40, 58, 0.5), rgba(28, 14, 20, 0.78));
  box-shadow: 0 10px 24px rgba(8, 3, 6, 0.12);
  transition: border-color 0.16s ease, background 0.16s ease;
}

.lb-metric:hover { border-color: var(--line-strong); background: linear-gradient(165deg, rgba(116, 48, 68, 0.55), rgba(32, 16, 24, 0.84)); }

.lb-metric-label {
  margin: 0;
  color: #f0d0db;
  font-size: 0.72rem;
  font-weight: 640;
  letter-spacing: 0.08em;
  text-transform: uppercase;
}

.lb-metric-value {
  margin: 8px 0 0;
  color: var(--ink);
  font-family: "Fraunces", Georgia, serif;
  font-size: clamp(1.35rem, 2vw, 1.8rem);
  font-weight: 560;
  letter-spacing: -0.03em;
  line-height: 1.05;
  word-break: break-word;
}

.lb-metric-detail { margin: 7px 0 0; color: var(--muted); font-size: 0.8rem; line-height: 1.35; }

.lb-context { display: flex; flex-wrap: wrap; gap: 8px; margin: 0 0 4px; }

.lb-steps {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 12px;
}

.lb-steps article {
  padding: 16px 16px 15px;
  border: 1px solid var(--line);
  border-radius: 18px;
  background: rgba(36, 18, 26, 0.5);
}

.lb-steps article span {
  color: var(--rose);
  font-size: 0.7rem;
  font-weight: 640;
  letter-spacing: 0.12em;
}

.lb-steps h3 {
  margin: 8px 0 0 !important;
  color: var(--ink) !important;
  font-family: "Outfit", sans-serif !important;
  font-size: 1.02rem !important;
  font-weight: 640 !important;
}

.lb-steps p { margin: 6px 0 0; color: var(--muted); font-size: 0.9rem; line-height: 1.45; }

.lb-footnote { margin: 14px 2px 0 !important; font-size: 0.88rem; }

[data-testid="stVerticalBlockBorderWrapper"] {
  background: linear-gradient(180deg, rgba(58, 28, 40, 0.48), rgba(22, 12, 18, 0.62));
  border: 1px solid var(--line) !important;
  border-radius: 20px !important;
  box-shadow: var(--shadow);
  padding-top: 8px;
}

[data-testid="stWidgetLabel"] p, [data-testid="stMarkdownContainer"] p {
  color: inherit;
}

[data-testid="stWidgetLabel"] p, label[data-testid="stWidgetLabel"] {
  color: #f7e7ed !important;
  font-weight: 560 !important;
}

[data-testid="stCaptionContainer"] p { color: var(--muted) !important; font-size: 0.84rem !important; }

div[data-testid="stFileUploader"] {
  padding: 8px;
  border: 1px dashed rgba(240, 180, 198, 0.7);
  border-radius: 16px;
  background: rgba(22, 10, 16, 0.28);
}

div[data-testid="stFileUploader"] section {
  background: transparent !important;
  border: 0 !important;
}

div[data-testid="stFileUploader"] small,
div[data-testid="stFileUploader"] span { color: var(--muted) !important; }

div[data-testid="stFileUploader"] button,
[data-testid="stBaseButton-secondary"] {
  border-radius: 12px !important;
  border: 1px solid var(--line-strong) !important;
  background: rgba(74, 32, 48, 0.38) !important;
  color: #f8e3ea !important;
  font-weight: 600 !important;
  transition: border-color 0.15s ease, background 0.15s ease, box-shadow 0.15s ease;
}

div[data-testid="stFileUploader"] button:hover,
[data-testid="stBaseButton-secondary"]:hover {
  border-color: var(--blush) !important;
  background: rgba(141, 48, 72, 0.42) !important;
}

[data-testid="stBaseButton-primary"],
button[kind="primary"] {
  border: 0 !important;
  border-radius: 12px !important;
  background: linear-gradient(135deg, #f8d5e1 0%, #e090ab 100%) !important;
  color: #3a1824 !important;
  font-weight: 680 !important;
  letter-spacing: 0.01em;
  box-shadow: 0 8px 20px rgba(196, 83, 115, 0.22);
  transition: background 0.15s ease, box-shadow 0.15s ease;
}

[data-testid="stBaseButton-primary"]:hover,
button[kind="primary"]:hover {
  background: linear-gradient(135deg, #ffe7ef 0%, #f0b4c6 100%) !important;
  box-shadow: 0 10px 26px rgba(196, 83, 115, 0.32);
}

button:focus-visible,
[data-testid="stFileUploader"] button:focus-visible,
summary:focus-visible,
[role="slider"]:focus-visible {
  outline: 2px solid var(--blush) !important;
  outline-offset: 2px !important;
}

[data-testid="stSlider"] [role="slider"] {
  background: var(--blush) !important;
  border: 2px solid #fff7f8 !important;
  box-shadow: 0 0 0 4px rgba(240, 180, 198, 0.2);
}

[data-testid="stAlert"] {
  border-radius: 14px !important;
  border: 1px solid var(--line-strong) !important;
  background: rgba(48, 22, 34, 0.78) !important;
  color: var(--ink) !important;
}

[data-testid="stVideo"] {
  overflow: hidden;
  border: 1px solid var(--line);
  border-radius: 16px;
  background: #10090d;
}

[data-testid="stVideo"] video { border-radius: 14px; width: 100%; }

[data-testid="stImage"] {
  overflow: hidden;
  border: 1px solid var(--line);
  border-radius: 14px;
  background: rgba(16, 9, 13, 0.55);
}

[data-testid="stImage"] img { border-radius: 12px; }

[data-testid="stImage"] figcaption,
[data-testid="stImageCaption"],
[data-testid="stCaption"] {
  color: #f0d0db !important;
}

[data-testid="stPlotlyChart"] {
  border: 1px solid var(--line);
  border-radius: 18px;
  background: linear-gradient(180deg, rgba(54, 26, 38, 0.5), rgba(18, 10, 15, 0.62));
  padding: 4px 6px 0;
}

[data-testid="stExpander"] {
  border: 1px solid var(--line) !important;
  border-radius: 16px !important;
  background: rgba(32, 16, 24, 0.5) !important;
  overflow: hidden;
}

[data-testid="stExpander"] details summary,
[data-testid="stExpander"] summary span,
[data-testid="stExpander"] p {
  color: var(--ink) !important;
  font-weight: 600;
}

[data-testid="stExpander"] details:hover { background: rgba(74, 32, 48, 0.22); }

[data-testid="stDataFrame"] {
  border: 1px solid var(--line);
  border-radius: 16px;
  overflow: hidden;
}

[data-testid="stJson"],
[data-testid="stJson"] pre {
  border-radius: 12px;
  color: #f7e7ed !important;
}

[data-testid="stProgress"] > div {
  height: 8px;
  overflow: hidden;
  border-radius: 999px;
  background: rgba(246, 201, 216, 0.14) !important;
}

[data-testid="stProgress"] > div > div {
  background: linear-gradient(90deg, #8d3048, #f0b4c6) !important;
}

hr { border-color: var(--line) !important; }
footer, [data-testid="stToolbar"] { color: var(--faint); }

@media (max-width: 980px) {
  .lb-metrics, .lb-spec { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .lb-hero { grid-template-columns: 1fr; }
  .lb-pills { justify-content: flex-start; max-width: none; }
}

@media (max-width: 720px) {
  .block-container { padding-left: 1rem; padding-right: 1rem; }
  .lb-steps, .lb-metrics, .lb-spec { grid-template-columns: 1fr; }
  .lb-hero { padding: 16px; }
  [data-testid="stHorizontalBlock"] { flex-wrap: wrap !important; gap: 0.75rem !important; }
  [data-testid="stHorizontalBlock"] > [data-testid="stColumn"],
  [data-testid="stHorizontalBlock"] > [data-testid="column"] {
    width: 100% !important;
    flex: 1 1 100% !important;
    min-width: 100% !important;
  }
}
</style>
"""
