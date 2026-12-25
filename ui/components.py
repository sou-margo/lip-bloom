"""Small UI helpers."""
import plotly.express as px

PALETTE = ["#91d3a7", "#f2c879", "#77b9d4", "#d59bcc"]

def chart(df, y, title, y_label=None):
    fig = px.line(df, x="time_seconds", y=y, title=title, labels={"time_seconds":"Time (s)", y:y_label or y}, color_discrete_sequence=PALETTE)
    fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(12,20,18,.45)", margin=dict(l=12,r=12,t=46,b=12), height=270, title_font_size=16, font_family="DM Sans")
    fig.update_xaxes(gridcolor="rgba(180,210,190,.10)"); fig.update_yaxes(gridcolor="rgba(180,210,190,.10)")
    return fig
