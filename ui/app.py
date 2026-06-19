import requests
import streamlit as st


API_URL = "http://127.0.0.1:8000/query"


st.set_page_config(
    page_title="RepoMind",
    layout="wide",
    initial_sidebar_state="collapsed"
)


st.markdown(
"""
<style>

.stApp{
background:
radial-gradient(circle at top left,#07111f,#030712);
color:white;
}

.block-container{
padding-top:2rem;
max-width:1400px;
}

.title{
font-size:70px;
font-weight:800;
text-align:center;

background:
linear-gradient(
90deg,
#60a5fa,
#38bdf8,
#8b5cf6
);

-webkit-background-clip:text;
-webkit-text-fill-color:transparent;

margin-bottom:0px;
}

.subtitle{

text-align:center;

color:#9ca3af;

margin-bottom:40px;

font-size:18px;

}

.chat-card{

background:
rgba(255,255,255,.05);

backdrop-filter:
blur(30px);

padding:25px;

border-radius:24px;

border:

1px solid rgba(
255,
255,
255,
0.08
);

box-shadow:

0 20px 80px
rgba(
0,
0,
0,
0.3
);

}

.source{

background:

rgba(
255,
255,
255,
0.04
);

padding:10px;

margin-top:10px;

border-radius:12px;

}

.user{

background:

linear-gradient(
90deg,
#2563eb,
#7c3aed
);

}

.assistant{

background:

rgba(
255,
255,
255,
0.04
);

}

</style>
""",
unsafe_allow_html=True
)


st.markdown(
"""
<div class='title'>
RepoMind
</div>

<div class='subtitle'>
3D Retrieval Augmented Intelligence
</div>
""",
unsafe_allow_html=True
)


if "messages" not in st.session_state:

    st.session_state.messages=[]


for m in st.session_state.messages:

    cls=(
        "user"

        if

        m["role"]=="user"

        else

        "assistant"
    )

    with st.chat_message(
        m["role"]
    ):

        st.markdown(

            f"""

<div class='chat-card {cls}'>

{m["content"]}

</div>

""",

            unsafe_allow_html=True

        )


query=st.chat_input(
"Ask repositories..."
)


if query:


    st.session_state.messages.append({

        "role":
        "user",

        "content":
        query

    })


    with st.chat_message(
        "user"
    ):

        st.markdown(

f"""

<div class='chat-card user'>

{query}

</div>

""",

unsafe_allow_html=True

)


    with st.spinner(
        "Retrieving..."
    ):


        r=(
            requests.post(
                API_URL,
                json={
                    "query":
                    query
                }
            )
        )


        data=(
            r.json()
        )


    answer=(
        data[
            "answer"
        ]
    )


    sources=(
        data[
            "sources"
        ]
    )


    src=""


    for s in sources:

        src+=(

f"""

<div class='source'>

📄 {s["repo"]}

</div>

"""

        )


    final=(

f"""

<div class='chat-card assistant'>

{answer}

<hr>

{src}

</div>

"""

    )


    st.session_state.messages.append({

        "role":

        "assistant",

        "content":

        final

    })


    with st.chat_message(
        "assistant"
    ):

        st.markdown(

            final,

            unsafe_allow_html=True

        )