import streamlit as st

st.set_page_config(
    page_title="NEXUS — The Hand Is the Next Computing Platform",
    page_icon="◌",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Space+Grotesk:wght@400;500;600;700&display=swap');
    :root { --ink:#f4f5f7; --muted:#9296a3; --line:rgba(255,255,255,.11); --panel:#111216; --blue:#8bd8ff; --amber:#eeb982; }
    .stApp { background: #08090b; color:var(--ink); }
    [data-testid="stHeader"] { background:rgba(8,9,11,.75); }
    [data-testid="stSidebar"] { background:#0d0e11; }
    .block-container { max-width: 1240px; padding: 1.2rem 3rem 5rem; }
    h1,h2,h3,h4,p,div,span,button { font-family:'Space Grotesk', sans-serif; }
    h1 { font-size:clamp(3.8rem,8vw,7.6rem)!important; line-height:.91!important; letter-spacing:-.075em!important; margin:0!important; font-weight:600!important; }
    h2 { font-size:clamp(2rem,4vw,4rem)!important; letter-spacing:-.055em!important; line-height:.98!important; }
    h3 { letter-spacing:-.025em; }
    .mono, .eyebrow, .spec, .tag { font-family:'DM Mono', monospace!important; text-transform:uppercase; letter-spacing:.12em; font-size:.68rem; }
    .eyebrow { color:var(--blue); margin:0 0 1.25rem; }
    .topbar { display:flex; justify-content:space-between; align-items:center; padding:.7rem 0 5rem; border-bottom:1px solid var(--line); }
    .wordmark { font-weight:700; letter-spacing:.18em; font-size:1.05rem; }
    .wordmark span { color:var(--blue); }
    .topmeta { color:var(--muted); font: .67rem 'DM Mono',monospace; letter-spacing:.13em; text-transform:uppercase; }
    .hero { padding: 7rem 0 6rem; position:relative; }
    .hero-copy { max-width:760px; }
    .hero-copy p { color:#b3b6c0; font-size:1.18rem; line-height:1.55; max-width:590px; margin:2rem 0 2.25rem; }
    .hero-actions { display:flex; gap:.8rem; flex-wrap:wrap; }
    .hero-art { margin-top:4rem; border:1px solid var(--line); border-radius:28px; background:radial-gradient(circle at 53% 45%, rgba(139,216,255,.1), transparent 33%),linear-gradient(135deg,#15171b,#0b0c0f 60%); min-height:390px; overflow:hidden; position:relative; }
    .hero-art:after { content:'NXS / FORM FACTOR STUDY 01'; position:absolute; left:24px; bottom:20px; color:#6d717c; font: .63rem 'DM Mono',monospace; letter-spacing:.14em; }
    .hero-art svg { width:100%; height:390px; }
    .stButton>button { border:1px solid rgba(255,255,255,.23); border-radius:999px; background:transparent; color:#f6f6f6; padding:.65rem 1.1rem; font-size:.82rem; transition:.2s ease; }
    .stButton>button:hover { border-color:var(--blue); color:var(--blue); background:rgba(139,216,255,.07); }
    .primary-btn button { background:#f0f2f3!important; color:#090a0c!important; border-color:#f0f2f3!important; }
    .primary-btn button:hover { background:var(--blue)!important; border-color:var(--blue)!important; }
    .statrow { display:grid; grid-template-columns:repeat(4,1fr); border-top:1px solid var(--line); border-bottom:1px solid var(--line); margin:1rem 0 8rem; }
    .stat { padding:1.3rem 1.2rem 1.4rem 0; border-right:1px solid var(--line); }
    .stat:not(:first-child) { padding-left:1.2rem; }
    .stat:last-child { border:0; }
    .stat b { display:block; font-size:1.65rem; letter-spacing:-.06em; }
    .stat small { color:var(--muted); font: .64rem 'DM Mono',monospace; text-transform:uppercase; letter-spacing:.1em; }
    .section { padding:1rem 0 7rem; }
    .section-intro { color:var(--muted); max-width:480px; line-height:1.6; font-size:1rem; }
    .card { border:1px solid var(--line); border-radius:18px; background:linear-gradient(145deg,rgba(255,255,255,.055),rgba(255,255,255,.015)); padding:1.35rem; min-height:210px; }
    .card .num { color:var(--blue); font: .72rem 'DM Mono',monospace; }
    .card h3 { font-size:1.25rem; margin:2.3rem 0 .65rem; }
    .card p { color:var(--muted); line-height:1.55; font-size:.9rem; }
    .module-shell { border:1px solid var(--line); border-radius:22px; padding:1rem; background:#0c0d10; }
    .module-copy { background:#15171b; border-radius:15px; padding:1.2rem; min-height:220px; }
    .module-copy h3 { margin-top:.6rem; font-size:1.65rem; }
    .module-copy p { color:#aeb1bb; line-height:1.55; }
    .module-visual { min-height:220px; display:flex; align-items:center; justify-content:center; border-radius:15px; background:radial-gradient(circle,rgba(139,216,255,.11),transparent 58%),#0e0f12; }
    .module-ring { width:158px; height:158px; border-radius:50%; border:16px solid #777b82; box-shadow: inset 0 0 0 4px #c5c9cc, 0 0 38px rgba(139,216,255,.14); position:relative; }
    .module-ring:after { content:''; position:absolute; width:35px; height:35px; right:25px; top:-20px; border-radius:10px; background:linear-gradient(145deg,#dce1e4,#5e636b); box-shadow:0 0 25px rgba(139,216,255,.3); }
    .tag { color:#8f96a4; display:inline-block; border:1px solid var(--line); border-radius:99px; padding:.38rem .6rem; }
    .diagram { border:1px solid var(--line); border-radius:20px; padding:1.2rem; min-height:290px; background:#0e0f12; }
    .diagram h4 { margin:.5rem 0 0; font-size:1rem; }
    .diagram p { color:var(--muted); font-size:.82rem; line-height:1.5; }
    .usecase { padding:1.45rem 0; border-top:1px solid var(--line); }
    .usecase h3 { margin:.2rem 0 .45rem; }
    .usecase p { color:var(--muted); margin:0; line-height:1.5; }
    .cta { border:1px solid rgba(139,216,255,.35); border-radius:24px; padding:3.8rem; background:radial-gradient(circle at 90% 10%,rgba(139,216,255,.13),transparent 35%),#0c1014; }
    .cta h2 { max-width:650px; }
    .fineprint { color:#6e727c; font-size:.7rem; line-height:1.5; }
    @media (max-width:700px) { .block-container{padding:1rem 1.1rem 4rem}.topbar{padding-bottom:3rem}.hero{padding:4rem 0}.statrow{grid-template-columns:repeat(2,1fr);margin-bottom:4rem}.stat{border-bottom:1px solid var(--line)}.hero-art{min-height:250px}.hero-art svg{height:250px}.cta{padding:2rem 1.4rem} }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="topbar"><div class="wordmark">NEXUS<span>·</span>01</div><div class="topmeta">MODULAR HUMAN INTERFACE / 2026</div></div>', unsafe_allow_html=True)

st.markdown(
    '''<section class="hero"><div class="hero-copy"><p class="eyebrow">A new class of wearable computer</p><h1>The hand is<br>the next<br>computing platform.</h1><p>A modular, self-sustaining multi-finger wearable ecosystem. NEXUS turns natural gestures into seamless computing through distributed intelligence, precise haptics, and a private intra-body data bus.</p></div></section>''',
    unsafe_allow_html=True,
)

st.markdown(
    '''<div class="hero-art"><svg viewBox="0 0 1200 390" fill="none" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="metal" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#E8EDF0"/><stop offset=".3" stop-color="#747B84"/><stop offset=".56" stop-color="#C8CDD0"/><stop offset="1" stop-color="#4B5057"/></linearGradient><filter id="glow"><feGaussianBlur stdDeviation="5"/></filter></defs><path d="M160 235 C380 90 665 100 1040 235" stroke="#8BD8FF" stroke-opacity=".12" stroke-width="2"/><path d="M160 235 C380 90 665 100 1040 235" stroke="#8BD8FF" stroke-opacity=".9" stroke-width="2" stroke-dasharray="3 16"/><circle cx="160" cy="235" r="6" fill="#8BD8FF" filter="url(#glow)"/><circle cx="1040" cy="235" r="6" fill="#8BD8FF" filter="url(#glow)"/><g transform="translate(425 78) rotate(-10)"><ellipse cx="130" cy="115" rx="91" ry="106" stroke="#8BD8FF" stroke-opacity=".3" stroke-width="20" filter="url(#glow)"/><ellipse cx="130" cy="115" rx="89" ry="104" stroke="url(#metal)" stroke-width="19"/><ellipse cx="130" cy="115" rx="62" ry="77" stroke="#282C31" stroke-width="4"/><rect x="103" y="8" width="54" height="24" rx="8" fill="#D9E0E3"/><circle cx="130" cy="20" r="5" fill="#8BD8FF"/></g><g transform="translate(682 88) rotate(12)"><ellipse cx="145" cy="110" rx="103" ry="118" stroke="url(#metal)" stroke-width="19"/><ellipse cx="145" cy="110" rx="74" ry="89" stroke="#292D32" stroke-width="4"/><rect x="116" y="-9" width="58" height="31" rx="9" fill="#D9E0E3"/><path d="M123 6h44" stroke="#8BD8FF" stroke-width="3"/></g><g opacity=".7"><circle cx="520" cy="242" r="3" fill="#EEB982"/><circle cx="617" cy="218" r="3" fill="#EEB982"/><circle cx="768" cy="206" r="3" fill="#EEB982"/></g></svg></div>''',
    unsafe_allow_html=True,
)

c1, c2 = st.columns(2)
with c1:
    st.markdown('<div class="primary-btn">', unsafe_allow_html=True)
    if st.button("Explore the architecture ↓", use_container_width=False):
        st.toast("Scroll to the distributed architecture.")
    st.markdown('</div>', unsafe_allow_html=True)
with c2:
    if st.button("View use cases →", use_container_width=False):
        st.toast("Scroll to contextual magic.")

st.markdown('<div class="statrow"><div class="stat"><b>5×</b><small>modular surfaces</small></div><div class="stat"><b>24/7</b><small>ambient sensing</small></div><div class="stat"><b>0.4ms</b><small>gesture latency target</small></div><div class="stat"><b>1 bus</b><small>private intra-body data</small></div></div>', unsafe_allow_html=True)

st.markdown('<section class="section"><p class="eyebrow">01 / Core innovation</p><h2>Distributed by design.</h2><p class="section-intro">One ring can sense. A hand can understand. NEXUS distributes sensors, power, and compute across the geometry of your hand—unlocking capability without compromising comfort.</p></section>', unsafe_allow_html=True)
cols = st.columns(3)
innovation = [
    ("01", "The two-finger bridge", "A bridged form factor eliminates ring rotation for precision optical sensors, while creating an ergonomic surface for touch, display, and expanded battery capacity."),
    ("02", "Magnetic pogo-pin docking", "Micro-magnetic bayonets let adjacent rings share power and high-speed data. A dedicated Power Extender can recharge a sensor ring on the fly."),
    ("03", "The intra-body data bus", "For non-adjacent rings, the skin becomes a private, ultra-low-power conductive wire—moving encrypted signals with a fraction of Bluetooth’s drain."),
]
for col, item in zip(cols, innovation):
    with col:
        st.markdown(f'<div class="card"><div class="num">{item[0]} / ARCHITECTURE</div><h3>{item[1]}</h3><p>{item[2]}</p></div>', unsafe_allow_html=True)

st.markdown('<section class="section"><p class="eyebrow">02 / Build your kit</p><h2>Camera lenses<br>for your fingers.</h2><p class="section-intro">Start with a Core Compute Hub. Add specialized “lenses” as your context changes. Each module is useful alone—and more powerful together.</p></section>', unsafe_allow_html=True)
modules = {
    "Core Compute Hub": ("CORE / 01", "The quiet center of the system", "Ultra-low-power neural processor, UWB/BLE radio, and primary solid-state micro-battery. Your hand’s always-on operating system.", "NEURAL PROCESSOR · UWB · BLE"),
    "Bio-Telemetry": ("BIO / 02", "Your body, in context", "Medical-grade continuous heart rate, SpO₂, skin temperature, and stress tracking stabilized by anti-rotation geometry.", "HR · SPO₂ · TEMPERATURE"),
    "Optic & Vision": ("OPTIC / 03", "See it. Capture it. Compute it.", "A miniature contextual camera and instant barcode/document scanner on the knuckle. Point, tap, understand.", "CONTEXT CAMERA · SCANNER"),
    "Haptic & Gesture": ("HAPTIC / 04", "Information you can feel", "High-definition micro-linear actuators deliver silent, private tactile navigation and spatial AR feedback.", "LRA ACTUATORS · 4D INPUT"),
    "Power Extender": ("POWER / 05", "Runtime, on demand", "A snap-on secondary battery pack that docks magnetically to double your runtime when the day runs long.", "SOLID-STATE · MAGNETIC DOCK"),
}
if "module" not in st.session_state:
    st.session_state.module = "Core Compute Hub"
with st.container():
    st.markdown('<div class="module-shell">', unsafe_allow_html=True)
    button_cols = st.columns(5)
    for col, name in zip(button_cols, modules):
        with col:
            if st.button(name, key=f"module_{name}", use_container_width=True):
                st.session_state.module = name
    meta, title, desc, specs = modules[st.session_state.module]
    left, right = st.columns([1, 1.35])
    with left:
        st.markdown(f'<div class="module-copy"><span class="tag">{meta}</span><h3>{title}</h3><p>{desc}</p><div class="mono" style="color:#8bd8ff">{specs}</div></div>', unsafe_allow_html=True)
    with right:
        st.markdown('<div class="module-visual"><div class="module-ring"></div></div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<section class="section"><p class="eyebrow">03 / Energy architecture</p><h2>Power that follows<br>the motion.</h2><p class="section-intro">A multi-layered architecture stretches a single dock charge far beyond standard wearables—without asking the user to think about power.</p></section>', unsafe_allow_html=True)
d1, d2, d3 = st.columns(3)
diagrams = [
    ("THERMOELECTRIC GENERATION", "34°C → trickle", '<svg viewBox="0 0 300 130"><path d="M35 28h230v75H35z" fill="#17191e" stroke="#777"/><path d="M65 50h170M65 72h170M65 94h170" stroke="#E8B67D" stroke-width="4"/><path d="M145 6v25M145 103v20" stroke="#8BD8FF" stroke-width="2"/><path d="M136 16l9-10 9 10" stroke="#8BD8FF" stroke-width="2"/><path d="M136 113l9 10 9-10" stroke="#8BD8FF" stroke-width="2"/></svg>', "Flexible inner-band strips convert the natural temperature differential between warm skin and ambient air into continuous trickle power."),
    ("KINETIC MICRO-HARVESTING", "motion → charge", '<svg viewBox="0 0 300 130"><path d="M36 78c38-65 73 65 111 0s73 65 117 0" stroke="#8BD8FF" stroke-width="3" fill="none"/><circle cx="92" cy="53" r="13" fill="#E8B67D"/><circle cx="207" cy="53" r="13" fill="#E8B67D"/><path d="M92 53l28-28M207 53l28-28" stroke="#E8B67D" stroke-width="2"/></svg>', "Miniaturized piezoelectric and oscillating elements capture the natural movement of an everyday hand."),
    ("UNIFIED DROP-IN CASE", "one tray → all rings", '<svg viewBox="0 0 300 130"><rect x="42" y="27" width="216" height="78" rx="18" fill="#17191e" stroke="#777"/><circle cx="94" cy="66" r="22" stroke="#C8CDD0" stroke-width="7"/><circle cx="154" cy="66" r="22" stroke="#C8CDD0" stroke-width="7"/><circle cx="214" cy="66" r="22" stroke="#C8CDD0" stroke-width="7"/><path d="M93 10v17M153 10v17M213 10v17" stroke="#8BD8FF" stroke-width="2"/></svg>', "An AirPods-style magnetic tray wirelessly charges the complete multi-ring kit simultaneously."),
]
for col, (heading, sub, svg, copy) in zip((d1,d2,d3), diagrams):
    with col:
        st.markdown(f'<div class="diagram"><div class="mono" style="color:#8bd8ff">{heading}</div>{svg}<h4>{sub}</h4><p>{copy}</p></div>', unsafe_allow_html=True)

st.markdown('<section class="section"><p class="eyebrow">04 / Contextual magic</p><h2>Useful before<br>it feels futuristic.</h2></section>', unsafe_allow_html=True)
usecases = [
    ("A", "The natural “Shaka” call", "Thumb + pinky become a private phone. A directional beamforming mic sits near your mouth; bone-conduction audio sits near your ear. Zero earbuds required."),
    ("B", "Spatial computing controller", "Full-hand, camera-free micro-gesture tracking and precision haptics give AR glasses and VR headsets a tactile control layer."),
    ("C", "Field & creator capture", "Snap on the camera module for hands-free POV snapshots, QR/package scanning, or visual AI queries with a tap of the thumb."),
    ("D", "Silent navigation", "Directional haptic pulses guide you turn-by-turn while walking or cycling—without ever looking at a screen."),
]
for letter, title, copy in usecases:
    st.markdown(f'<div class="usecase"><div class="mono" style="color:#8bd8ff">{letter} / USE CASE</div><h3>{title}</h3><p>{copy}</p></div>', unsafe_allow_html=True)

st.markdown('<section class="section"><p class="eyebrow">05 / Market opportunity</p><h2>The ambient<br>computing moment.</h2></section>', unsafe_allow_html=True)
vc1, vc2, vc3 = st.columns(3)
for col, title, copy in zip((vc1,vc2,vc3), ("WHY NOW", "THE MODEL", "THE VISION"), ("Edge AI, solid-state micro-batteries, and screenless interfaces have converged. The infrastructure is finally ready for a new form factor.", "A razor-and-blade hardware ecosystem: Core Starter Kit first, then high-margin Lens modules and enterprise spatial-computing kits.", "NEXUS makes computing ambient, personal, and invisible—an interface that does not ask for your attention before it gives you capability.")):
    with col:
        st.markdown(f'<div class="card"><div class="num">{title}</div><p style="margin-top:2.5rem">{copy}</p></div>', unsafe_allow_html=True)

st.markdown('<div class="cta"><p class="eyebrow">A new category is taking shape.</p><h2>Build the interface<br>that meets people where they are.</h2><p class="section-intro">Request the full pitch deck and hardware roadmap to explore the architecture, opportunity, and launch path.</p></div>', unsafe_allow_html=True)
with st.form("investor_form"):
    f1, f2 = st.columns(2)
    with f1:
        name = st.text_input("Name", placeholder="Your name")
    with f2:
        email = st.text_input("Email", placeholder="you@company.com")
    note = st.text_area("What would you like to explore?", placeholder="Tell us a little about your interest.")
    submitted = st.form_submit_button("Request the full pitch deck →")
    if submitted:
        if name and email:
            st.success("Thanks — your request is queued for the NEXUS team.")
        else:
            st.warning("Please add your name and email so we know where to send the deck.")

st.markdown('<p class="fineprint" style="margin-top:3rem">NEXUS is an early-stage hardware concept. Product capabilities, specifications, and timelines are directional and subject to validation.</p>', unsafe_allow_html=True)
