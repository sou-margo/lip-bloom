"""Small UI helpers."""
import plotly.express as px

PALETTE = ["#f2a9c0", "#f4d1dc", "#cf6c89", "#bb8a9a"]

def chart(df, y, title, y_label=None):
    fig = px.line(df, x="time_seconds", y=y, title=title, labels={"time_seconds":"Time (s)", y:y_label or y}, color_discrete_sequence=PALETTE)
    fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(37,25,32,.22)", margin=dict(l=12,r=12,t=46,b=12), height=270, title_font_size=16, font_family="DM Sans", title_font_color="#f9e8ee")
    fig.update_xaxes(gridcolor="rgba(247,205,221,.10)", zerolinecolor="rgba(247,205,221,.12)"); fig.update_yaxes(gridcolor="rgba(247,205,221,.10)", zerolinecolor="rgba(247,205,221,.12)")
    return fig
