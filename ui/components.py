"""Presentation helpers for the LipBloom interface. Measurement math stays in src/."""
from __future__ import annotations

import math

import plotly.express as px

PALETTE = ["#f0b4c6", "#f6d5e0", "#c45373", "#8d3048"]
_FONT = "Outfit, Avenir Next, Segoe UI, sans-serif"
_INK = "#fff7f8"
_MUTED = "#f0d0db"
_GRID = "rgba(246, 201, 216, 0.16)"


def _missing(value) -> bool:
    if value is None:
        return True
    return isinstance(value, float) and math.isnan(value)


def format_metric(value, spec: str) -> str:
    if _missing(value):
        return "—"
    return format(value, spec)


def with_unit(value, spec: str, unit: str) -> str:
    text = format_metric(value, spec)
    if text == "—":
        return text
    return f"{text} {unit}"


def hero() -> str:
    return """
<header class="lb-hero">
  <div class="lb-hero-main">
    <div class="lb-mark" aria-hidden="true">LB</div>
    <div>
      <p class="lb-eyebrow">Computer vision · movement lab</p>
      <h1>LipBloom</h1>
      <p class="lb-lede">Thoughtful tools for measuring lip motion, frame by frame.</p>
    </div>
  </div>
  <div class="lb-pills">
    <span>Local analysis</span>
    <span>CPU ready</span>
    <span>Geometric only</span>
  </div>
  <ul class="lb-spec">
    <li><span>01</span> YuNet face detection</li>
    <li><span>02</span> 68-point LBF landmarks</li>
    <li><span>03</span> Face-width normalization</li>
    <li><span>04</span> No word or phoneme labels</li>
  </ul>
</header>
"""


def section(index: str, kicker: str, title: str, note: str = "") -> str:
    note_html = f'<p class="lb-section-note">{note}</p>' if note else ""
    return f"""
<div class="lb-section">
  <div class="lb-section-index">{index}</div>
  <div>
    <p class="lb-kicker">{kicker}</p>
    <h2>{title}</h2>
    {note_html}
  </div>
</div>
"""


def metric_board(items) -> str:
    cards = []
    for label, value, detail in items:
        cards.append(
            "<article class=\"lb-metric\">"
            f"<p class=\"lb-metric-label\">{label}</p>"
            f"<p class=\"lb-metric-value\">{value}</p>"
            f"<p class=\"lb-metric-detail\">{detail}</p>"
            "</article>"
        )
    return f"<div class=\"lb-metrics\">{''.join(cards)}</div>"


def context_line(meta: dict) -> str:
    parts = [
        f"Source {meta['width']}×{meta['height']}",
        with_unit(meta.get("fps"), ".2f", "fps"),
        with_unit(meta.get("duration_seconds"), ".2f", "s"),
        f"Every {meta['sample_every']} frame",
        f"{meta['processed_frames']} sampled",
    ]
    spans = "".join(f"<span>{part}</span>" for part in parts)
    return f"<div class=\"lb-context\">{spans}</div>"


def empty_state() -> str:
    return """
<section class="lb-empty">
  <div class="lb-section">
    <div class="lb-section-index">00</div>
    <div>
      <p class="lb-kicker">Method</p>
      <h2>From frames to measurements</h2>
    </div>
  </div>
  <div class="lb-steps">
    <article>
      <span>01</span>
      <h3>Landmarks</h3>
      <p>68-point facial landmarks define a mouth region of interest.</p>
    </article>
    <article>
      <span>02</span>
      <h3>Geometry</h3>
      <p>Lip shape is measured on each sampled frame and normalized by face width.</p>
    </article>
    <article>
      <span>03</span>
      <h3>Time</h3>
      <p>Opening, position, and velocity are summarized across the clip.</p>
    </article>
  </div>
  <p class="lb-footnote">Upload a face-visible video, choose the sampling settings, and select <strong>Start analysis</strong>. Activity labels and opening thresholds are geometric, clip-relative indicators. They do not identify words or phonemes.</p>
</section>
"""


def chart(df, y, title, y_label=None):
    label = y_label or y
    fig = px.line(
        df,
        x="time_seconds",
        y=y,
        title=title,
        labels={"time_seconds": "Time (s)", y: label},
        color_discrete_sequence=PALETTE,
    )
    fig.update_traces(
        mode="lines",
        line={"width": 2.4, "color": "#f0b4c6"},
        connectgaps=False,
        hovertemplate=f"Time %{{x:.2f}} s<br>{label}: %{{y:.4f}}<extra></extra>",
    )
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(22, 12, 18, 0.35)",
        margin={"l": 8, "r": 12, "t": 52, "b": 8},
        height=300,
        hovermode="x unified",
        font={"family": _FONT, "color": _INK, "size": 13},
        title={"font": {"family": _FONT, "size": 16, "color": _INK}, "x": 0.01, "xanchor": "left"},
        hoverlabel={
            "bgcolor": "#3a1c28",
            "bordercolor": "#f0b4c6",
            "font": {"family": _FONT, "color": _INK, "size": 13},
        },
    )
    axis = {
        "gridcolor": _GRID,
        "linecolor": "rgba(246, 201, 216, 0.28)",
        "zerolinecolor": "rgba(246, 201, 216, 0.24)",
        "tickfont": {"family": _FONT, "color": _INK, "size": 12},
        "title_font": {"family": _FONT, "color": _MUTED, "size": 12},
        "automargin": True,
    }
    fig.update_xaxes(**axis)
    fig.update_yaxes(**axis)
    return fig
