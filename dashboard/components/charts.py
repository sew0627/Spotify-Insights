import plotly.express as px


def popularity_chart(df):

    fig = px.histogram(
        df,
        x="popularity",
        nbins=20,
        marginal="box", # Adds a sleek box plot on top
        template="plotly_dark",
        color_discrete_sequence=['#1DB954'],
        labels={"popularity": "Track Popularity Score"}
    )
    
    fig.update_layout(
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        margin=dict(t=10, l=10, r=10, b=10),
        xaxis_title="",
        yaxis_title="Number of Tracks",
        font=dict(family="Inter", color="#B3B3B3")
    )
    fig.update_xaxes(showgrid=False, zeroline=False)
    fig.update_yaxes(showgrid=True, gridcolor="#282828", zeroline=False)

    return fig



def genre_chart(df):

    genre_count = (
        df.groupby("track_genre")
        .size()
        .reset_index(name="tracks")
        .sort_values(
            "tracks",
            ascending=False
        )
        .head(10)
    )


    fig = px.bar(
        genre_count,
        x="tracks",
        y="track_genre",
        orientation="h",
        template="plotly_dark",
        color_discrete_sequence=['#1DB954'],
        text="tracks" # Display count on bars
    )

    fig.update_layout(
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        margin=dict(t=10, l=10, r=20, b=10),
        xaxis_title="",
        yaxis_title="",
        font=dict(family="Inter", color="#B3B3B3"),
        yaxis={'categoryorder':'total ascending'}
    )
    fig.update_traces(textposition='outside', textfont_color="#FFFFFF")
    fig.update_xaxes(showgrid=False, zeroline=False, showticklabels=False)
    fig.update_yaxes(showgrid=False, zeroline=False)

    return fig



def audio_chart(df):

    audio = {

        "Feature":[
            "Danceability",
            "Energy",
            "Valence",
            "Acousticness",
            "Speechiness"
        ],

        "Value":[

            df["danceability"].mean(),
            df["energy"].mean(),
            df["valence"].mean(),
            df["acousticness"].mean(),
            df["speechiness"].mean()

        ]

    }


    fig = px.bar(
        audio,
        x="Feature",
        y="Value",
        template="plotly_dark",
        color_discrete_sequence=['#1DB954'],
        text_auto='.2f'
    )
    
    fig.update_layout(
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        margin=dict(t=10, l=10, r=10, b=10),
        xaxis_title="",
        yaxis_title="Average Value",
        font=dict(family="Inter", color="#B3B3B3")
    )
    fig.update_traces(textposition='outside', textfont_color="#FFFFFF")
    fig.update_xaxes(showgrid=False, zeroline=False)
    fig.update_yaxes(showgrid=False, zeroline=False, showticklabels=False)

    return fig
