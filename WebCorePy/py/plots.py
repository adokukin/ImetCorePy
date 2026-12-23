import numpy as np
import plotly.graph_objects as go


def plot_actual_vs_predicted(y_true, y_pred, method_name, filename, compound_names):

    y_true = np.asarray(y_true, dtype=float).ravel()
    y_pred = np.asarray(y_pred, dtype=float).ravel()

    if len(y_true) != len(y_pred):
        raise ValueError("Размеры массивов не совпадают")       

    
    low = min(y_true.min(), y_pred.min())
    high = max(y_true.max(), y_pred.max())

    margin = (high - low) * 0.05 or 1.0

    low -= margin
    high += margin

    fig = go.Figure()

    
    fig.add_trace(go.Scatter(
        x=[low, high],
        y=[low, high],
        mode="lines",
        line=dict(
            color="black",
            width=1
        ),
        hoverinfo="skip",
        showlegend=False
    ))

    # Экспериментальные и прогнозируемые значения
    fig.add_trace(go.Scatter(
        x=y_pred,
        y=y_true,
        mode="markers",
        text=compound_names,
        marker=dict(
            size=6,
            color="royalblue",
            opacity=1
        ),
        hovertemplate=(
            "<b>%{text}</b><br>"
            "Прогноз: %{x:.4f} А<br>"
            "Эксп: %{y:.4f} А"
            "<extra></extra>"
        ),
        showlegend=False
    ))

    fig.update_layout(
        template="plotly_white",
        width=600,
        height=640,
        margin=dict(l=70, r=30, t=30, b=110),
        hovermode="closest",
        plot_bgcolor="white",
        paper_bgcolor="white",
        font=dict(
            family="Arial",
            size=15,
            color="black"
        ),

        xaxis=dict(
            title="Прогноз \"а\", A",
            range=[low, high],
            showline=True,
            mirror=True,
            linecolor="black",
            gridcolor="#e5e5e5",    
            zeroline=False,
            constrain="domain"
        ),

        yaxis=dict(
            title="Эксп. \"а\", A",
            range=[low, high],
            showline=True,
            mirror=True,
            linecolor="black",
            gridcolor="#e5e5e5",
            zeroline=False,
            scaleanchor="x",
            scaleratio=1,
            constrain="domain"
        )
    )

    fig.add_annotation(
        text=method_name,
        x=0.5,
        y=-0.16,
        xref="paper",
        yref="paper",
        showarrow=False,
        font=dict(size=17)
    )

    fig.write_html(
        filename,
        include_plotlyjs="directory",
        full_html=True,
        config={
            "displaylogo": False,
            "scrollZoom": True
        }
    )