import streamlit as st
from tv_controller import PhilipsTV

st.set_page_config(page_title="Controle Philips", layout="centered")

# Configuração na Barra Lateral
st.sidebar.title("Configurações")
tv_ip = st.sidebar.text_input("IP da TV", value="192.168.1.100")
remote = PhilipsTV(tv_ip)

st.title("📺 Smart Remote")

# Layout de Botões
col1, col2, col3 = st.columns(3)

with col2:
    if st.button("🔼 CH +"): remote.send_key("ChannelStepUp")

col1, col2, col3 = st.columns(3)
with col1:
    if st.button("🔉 Vol -"): remote.send_key("VolumeDown")
with col2:
    if st.button("🏠 Home"): remote.send_key("Home")
with col3:
    if st.button("🔊 Vol +"): remote.send_key("VolumeUp")

with col2:
    if st.button("🔽 CH -"): remote.send_key("ChannelStepDown")

st.divider()
if st.button("🔴 Power", use_container_width=True):
    remote.send_key("Standby")