
import streamlit as st
import streamlit.components.v1 as components
import plotly.graph_objects as go
import pycountry
import json
import random
from google import genai

# ================= CONFIG =================
st.set_page_config(
    page_title="Digital Culture Guardian",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

MODEL = "gemini-3.5-flash-lite"

try:
    api_key = st.secrets.get("GEMINI_API_KEY", "")
    client = genai.Client(api_key=api_key) if api_key else None
except Exception:
    client = None

# ================= STYLE =================
st.markdown("""
<style>
.stApp {
    background:
    radial-gradient(circle at 15% 15%, #193b59 0%, transparent 35%),
    linear-gradient(135deg,#061321,#0b1c2d,#101a2a);
    color:#f5ead1;
}
section[data-testid="stSidebar"] {
    background:linear-gradient(180deg,#071321,#142b40);
    border-right:1px solid #b99756;
}
h1,h2,h3 {
    color:#e5c47b !important;
}
p,label {
    color:#e5e5e5;
}
div.stButton > button {
    background:linear-gradient(100deg,#a77b36,#e7cd8b);
    color:#071321;
    border:1px solid #f2d99e;
    border-radius:12px;
    font-weight:bold;
    min-height:45px;
}
div.stButton > button:hover {
    background:linear-gradient(100deg,#e7cd8b,#ffffff);
    color:#071321;
    border:1px solid white;
}
.panel {
    background:linear-gradient(135deg,#132d43,#0b1b2b);
    border:1px solid #92794c;
    border-radius:18px;
    padding:22px;
    margin:12px 0;
    box-shadow:0 8px 25px #0005;
}
.hero {
    padding:35px 25px;
    border:1px solid #b99756;
    border-radius:22px;
    background:linear-gradient(110deg,#102c43,#142033,#202b3d);
    text-align:center;
    margin-bottom:22px;
}
.hero h1 {
    font-size:clamp(28px,5vw,48px);
    letter-spacing:2px;
}
.small {
    color:#9fc9db;
    letter-spacing:2px;
    font-size:12px;
}
</style>
""", unsafe_allow_html=True)

# ================= DATA =================
PAGES = [
    "Home Command Center",
    "AI Knowledge Oracle",
    "Voice AI",
    "Earth 3D Globe",
    "World Atlas",
    "World Culture",
    "Historical Timeline",
    "World Monuments",
    "Knowledge Quiz",
    "About Project"
]

if "page" not in st.session_state:
    st.session_state.page = PAGES[0]

if st.session_state.page not in PAGES:
    st.session_state.page = PAGES[0]

if "chat" not in st.session_state:
    st.session_state.chat = []

if "voice_answer" not in st.session_state:
    st.session_state.voice_answer = ""

def hero(kicker, heading, subtitle):
    st.markdown(f"""
    <div class="hero">
      <div class="small">{kicker}</div>
      <h1>{heading}</h1>
      <p>{subtitle}</p>
    </div>
    """, unsafe_allow_html=True)

def ask_ai(question):
    if not client:
        return "Gemini API key नहीं मिली। अपनी .streamlit/secrets.toml फाइल जाँचें।"
    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=(
                "You are Digital Culture Guardian, a knowledgeable and friendly "
                "world history, geography and culture assistant. Give accurate, "
                "clear and useful answers. Reply in the language used by the user.\n\n"
                + question
            )
        )
        return response.text or "AI ने कोई जवाब नहीं दिया।"
    except Exception as e:
        return "AI Error: " + str(e)

# ================= SIDEBAR =================
with st.sidebar:
    st.markdown("# 🌍 DCG")
    st.markdown("### DIGITAL CULTURE GUARDIAN")
    st.caption("ROYAL HERITAGE • FUTURE INTELLIGENCE")
    st.divider()

    for item in PAGES:
        if st.button(item, key="nav_" + item, use_container_width=True):
            st.session_state.page = item
            st.rerun()

    st.divider()
    st.caption("VERSION 16.0 | ROYAL FUTURE ATLAS")

page = st.session_state.page

# ================= HOME =================
if page == "Home Command Center":
    hero(
        "WELCOME TO A NEW WORLD OF DISCOVERY",
        "DIGITAL CULTURE GUARDIAN",
        "Explore the planet • Discover civilizations • Unlock world knowledge"
    )

    st.markdown("""
    <div class="panel">
      <h2>✦ THE WORLD IS YOURS TO EXPLORE</h2>
      <p>Welcome to your futuristic knowledge command center.
      Travel across countries, explore our planet, discover ancient
      civilizations and ask Artificial Intelligence anything.</p>
    </div>
    """, unsafe_allow_html=True)

    a,b,c = st.columns(3)
    with a:
        st.markdown('<div class="panel"><h2>🤖 AI ORACLE</h2><p>Ask questions and explore knowledge with Gemini AI.</p></div>', unsafe_allow_html=True)
        if st.button("OPEN AI", key="home_ai", use_container_width=True):
            st.session_state.page = "AI Knowledge Oracle"
            st.rerun()
    with b:
        st.markdown('<div class="panel"><h2>🌍 3D EARTH</h2><p>Explore the globe and discover countries around the world.</p></div>', unsafe_allow_html=True)
        if st.button("EXPLORE EARTH", key="home_earth", use_container_width=True):
            st.session_state.page = "Earth 3D Globe"
            st.rerun()
    with c:
        st.markdown('<div class="panel"><h2>🏛️ HERITAGE</h2><p>Discover monuments, history and global traditions.</p></div>', unsafe_allow_html=True)
        if st.button("DISCOVER", key="home_culture", use_container_width=True):
            st.session_state.page = "World Culture"
            st.rerun()

    st.markdown("## ✨ DISCOVERY MODULES")
    cols = st.columns(4)
    cards = [
        ("🗺️","World Atlas","Countries and capitals"),
        ("🎙️","Voice AI","Speak with AI"),
        ("📜","History","Explore the past"),
        ("🧠","Knowledge Quiz","Test your knowledge")
    ]
    for col, card in zip(cols,cards):
        with col:
            st.markdown(f'<div class="panel"><h3>{card[0]} {card[1]}</h3><p>{card[2]}</p></div>', unsafe_allow_html=True)

    st.success("SYSTEM ONLINE • DISCOVERY MODE ACTIVE")

# ================= AI =================
elif page == "AI Knowledge Oracle":
    hero("ARTIFICIAL INTELLIGENCE", "KNOWLEDGE ORACLE", "Your intelligent world knowledge companion")

    if not client:
        st.warning("Gemini API key connect नहीं है। secrets.toml में GEMINI_API_KEY जाँचें।")

    for message in st.session_state.chat:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    question = st.chat_input("Ask anything about the world, science, history or culture...")

    if question:
        st.session_state.chat.append({"role":"user","content":question})
        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):
            with st.spinner("AI is thinking..."):
                answer = ask_ai(question)
            st.markdown(answer)

        st.session_state.chat.append({"role":"assistant","content":answer})

    if st.button("CLEAR CHAT"):
        st.session_state.chat = []
        st.rerun()

# ================= VOICE AI =================
elif page == "Voice AI":
    hero("SPEAK • LISTEN • DISCOVER", "VOICE AI COMMAND CENTER", "Talk to your AI knowledge assistant")

    language = st.selectbox(
        "Answer language",
        ["Hindi","English","Hinglish"]
    )

    audio = st.audio_input("🎙️ Record your question")
    typed = st.text_input("Or type your question")

    if st.button("✨ ASK VOICE AI", use_container_width=True):
        if not audio and not typed.strip():
            st.warning("पहले सवाल बोलें या लिखें।")
        elif not client:
            st.error("Gemini API key connect नहीं है।")
        else:
            try:
                from google.genai import types

                instructions = {
                    "Hindi":"Answer in Hindi using Devanagari.",
                    "English":"Answer in English.",
                    "Hinglish":"Answer in natural Hinglish."
                }[language]

                parts = [
                    "You are a helpful voice assistant. " + instructions
                ]

                if typed.strip():
                    parts.append("User question: " + typed.strip())

                if audio:
                    parts.append(
                        types.Part.from_bytes(
                            data=audio.getvalue(),
                            mime_type=audio.type or "audio/wav"
                        )
                    )

                with st.spinner("Listening and thinking..."):
                    result = client.models.generate_content(
                        model=MODEL,
                        contents=parts
                    )

                st.session_state.voice_answer = result.text or "No answer returned."

            except Exception as e:
                st.error("Voice AI Error: " + str(e))

    if st.session_state.voice_answer:
        st.markdown("### 🤖 AI RESPONSE")
        st.markdown(
            '<div class="panel">',
            unsafe_allow_html=True
        )
        st.write(st.session_state.voice_answer)
        st.markdown("</div>", unsafe_allow_html=True)

        speech = json.dumps(st.session_state.voice_answer, ensure_ascii=False)
        locale = "hi-IN" if language in ["Hindi","Hinglish"] else "en-IN"

        html = """
        <div style="background:#102437;padding:15px;border-radius:14px;border:1px solid #b99756;">
        <button onclick="speak()" style="padding:12px 20px;border-radius:10px;background:#e5c47b;font-weight:bold;">
        🔊 PLAY ANSWER</button>
        <button onclick="stop()" style="padding:12px 20px;border-radius:10px;">
        ⏹ STOP</button>
        <p id="status" style="color:#8fe7ff;">Voice ready</p>
        </div>
        <script>
        const text = __TEXT__;
        const locale = "__LOCALE__";
        function speak(){
            if(!window.speechSynthesis){return;}
            window.speechSynthesis.cancel();
            let u = new SpeechSynthesisUtterance(text);
            u.lang = locale;
            u.rate = 0.92;
            u.onstart = () => document.getElementById("status").innerText = "Speaking...";
            u.onend = () => document.getElementById("status").innerText = "Completed";
            window.speechSynthesis.speak(u);
        }
        function stop(){
            window.speechSynthesis.cancel();
            document.getElementById("status").innerText = "Stopped";
        }
        </script>
        """
        html = html.replace("__TEXT__",speech).replace("__LOCALE__",locale)
        components.html(html,height=120)

        if st.button("CLEAR ANSWER"):
            st.session_state.voice_answer = ""
            st.rerun()

# ================= GLOBE =================
elif page == "Earth 3D Globe":
    hero("PLANET EARTH", "EARTH 3D EXPLORER", "Explore our beautiful blue planet")

    country_names = sorted([c.name for c in pycountry.countries])
    selected = st.selectbox("SELECT A COUNTRY",country_names)

    fig = go.Figure(go.Choropleth(
        locations=[c.alpha_3 for c in pycountry.countries],
        z=[random.randint(1,100) for c in pycountry.countries],
        text=[c.name for c in pycountry.countries],
        colorscale=[
            [0,"#102d49"],
            [0.5,"#1689a8"],
            [1,"#e5c47b"]
        ],
        marker_line_color="#d5b46f",
        marker_line_width=0.35,
        showscale=False
    ))

    fig.update_layout(
        geo=dict(
            projection_type="orthographic",
            showland=True,
            landcolor="#193c50",
            showocean=True,
            oceancolor="#06182a",
            showcountries=True,
            countrycolor="#d4b46e",
            showcoastlines=True,
            coastlinecolor="#55cde6",
            bgcolor="rgba(0,0,0,0)"
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=0,r=0,t=0,b=0),
        height=600,
        font_color="white"
    )

    st.plotly_chart(fig,use_container_width=True,config={"scrollZoom":True})

    country = pycountry.countries.lookup(selected)
    st.markdown(f"""
    <div class="panel">
    <h2>🌐 {country.name}</h2>
    <p>ISO Country Code: {country.alpha_2}</p>
    <p>Country Alpha-3: {country.alpha_3}</p>
    </div>
    """,unsafe_allow_html=True)

    st.info("Globe को mouse से घुमाएँ और scroll से zoom करें। यह interactive geographic visualization है, live satellite image नहीं।")

# ================= WORLD ATLAS =================
elif page == "World Atlas":
    hero("GLOBAL DIRECTORY","WORLD COUNTRY ATLAS","Discover countries of the world")

    countries = sorted(list(pycountry.countries),key=lambda x:x.name)
    search = st.text_input("Search country")

    filtered = [
        c for c in countries
        if search.lower() in c.name.lower()
    ]

    st.write("Countries and territories found:",len(filtered))

    for i in range(0,len(filtered),3):
        cols = st.columns(3)
        for col,country in zip(cols,filtered[i:i+3]):
            with col:
                st.markdown(f"""
                <div class="panel">
                <h3>🌍 {country.name}</h3>
                <p>ISO: {country.alpha_2}</p>
                <p>Code: {country.alpha_3}</p>
                </div>
                """,unsafe_allow_html=True)

# ================= CULTURE =================
elif page == "World Culture":
    hero("GLOBAL HERITAGE","WORLD CULTURE","Traditions, festivals and civilizations")

    topics = [
        "Indian culture and traditions",
        "Japanese culture",
        "Egyptian civilization",
        "Greek civilization",
        "Chinese traditions",
        "African heritage",
        "European traditions",
        "Indigenous cultures"
    ]

    topic = st.selectbox("Choose a culture",topics)

    if st.button("EXPLORE CULTURE"):
        with st.spinner("Discovering..."):
            answer = ask_ai(
                "Explain " + topic +
                " with history, traditions, festivals, food, clothing and important facts."
            )
        st.markdown('<div class="panel">',unsafe_allow_html=True)
        st.markdown(answer)
        st.markdown("</div>",unsafe_allow_html=True)

# ================= HISTORY =================
elif page == "Historical Timeline":
    hero("TIME TRAVEL","HISTORICAL TIMELINE","Journey through the history of humanity")

    events = [
        ("Ancient Civilizations","Early cities and civilizations"),
        ("Ancient Egypt","Pyramids, pharaohs and hieroglyphs"),
        ("Indus Valley","Harappa and Mohenjo-daro"),
        ("Ancient Greece","Philosophy, art and democracy"),
        ("Roman Empire","Engineering, roads and architecture"),
        ("Medieval Period","Kingdoms, trade and cultural exchange"),
        ("Renaissance","Art, science and new ideas"),
        ("Industrial Revolution","Machines and modern industry"),
        ("Modern Era","Technology and global connections")
    ]

    for title,desc in events:
        st.markdown(f"""
        <div class="panel">
        <h3>📜 {title}</h3>
        <p>{desc}</p>
        </div>
        """,unsafe_allow_html=True)

    topic = st.text_input("Ask about any historical event")
    if st.button("EXPLORE HISTORY"):
        st.markdown(ask_ai(topic))

# ================= MONUMENTS =================
elif page == "World Monuments":
    hero("ARCHITECTURAL WONDERS","WORLD MONUMENTS","Discover the masterpieces of human history")

    monument = st.selectbox(
        "Choose a monument",
        [
            "Taj Mahal",
            "Great Wall of China",
            "Pyramids of Giza",
            "Colosseum",
            "Petra",
            "Machu Picchu",
            "Eiffel Tower",
            "Angkor Wat",
            "Statue of Liberty"
        ]
    )

    if st.button("DISCOVER MONUMENT"):
        st.markdown(ask_ai(
            "Explain the history, architecture, location, builders and importance of "
            + monument
        ))

# ================= QUIZ =================
elif page == "Knowledge Quiz":
    hero("TEST YOUR KNOWLEDGE","KNOWLEDGE CHALLENGE","Challenge your world knowledge")

    questions = [
        ("Which country has the Taj Mahal?","India",["India","China","Egypt","Italy"]),
        ("Which civilization built the pyramids of Giza?","Ancient Egypt",["Romans","Ancient Egypt","Greeks","Mayans"]),
        ("What is the capital of Japan?","Tokyo",["Seoul","Beijing","Tokyo","Bangkok"]),
        ("Which planet is known as the Red Planet?","Mars",["Venus","Mars","Jupiter","Saturn"]),
        ("Where is the Great Wall located?","China",["India","China","Japan","Nepal"])
    ]

    if "quiz_index" not in st.session_state:
        st.session_state.quiz_index = 0
        st.session_state.quiz_score = 0

    if st.session_state.quiz_index < len(questions):
        q,correct,options = questions[st.session_state.quiz_index]
        st.markdown(f'<div class="panel"><h2>Question {st.session_state.quiz_index+1}</h2><h3>{q}</h3></div>',unsafe_allow_html=True)

        answer = st.radio("Choose your answer",options,key="quiz_answer_"+str(st.session_state.quiz_index))

        if st.button("SUBMIT ANSWER"):
            if answer == correct:
                st.session_state.quiz_score += 1
                st.success("Correct answer!")
            else:
                st.info("Correct answer: " + correct)

            st.session_state.quiz_index += 1
            st.rerun()
    else:
        st.success("Quiz completed!")
        st.metric("YOUR SCORE",f"{st.session_state.quiz_score}/{len(questions)}")
        if st.button("PLAY AGAIN"):
            st.session_state.quiz_index = 0
            st.session_state.quiz_score = 0
            st.rerun()

# ================= ABOUT =================
elif page == "About Project":
    hero("OUR MISSION","ABOUT DIGITAL CULTURE GUARDIAN","Technology meets history and heritage")

    st.markdown("""
    <div class="panel">
    <h2>🌍 DIGITAL CULTURE GUARDIAN</h2>
    <p>A student AI project that brings together Artificial Intelligence,
    geography, history, culture and digital learning.</p>
    <h3>PROJECT FEATURES</h3>
    <ul>
    <li>Gemini AI knowledge assistant</li>
    <li>Voice question and spoken answer interface</li>
    <li>Interactive 3D Earth globe</li>
    <li>World country atlas</li>
    <li>Culture and history discovery</li>
    <li>World monuments explorer</li>
    <li>Interactive knowledge quiz</li>
    </ul>
    </div>
    """,unsafe_allow_html=True)

st.markdown("""
<hr>
<center style="color:#b99756">
DIGITAL CULTURE GUARDIAN • ROYAL HERITAGE FUTURE ATLAS
</center>
""",unsafe_allow_html=True)


