import streamlit as st
import json
import pandas as pd
from encryption import encrypt_data, hash_data

# --- SAYFA AYARLARI ---
st.set_page_config(page_title="CyberShield | Güvenli Veri İzleyici", layout="wide", page_icon="🛡️")

st.title("🛡️ CyberShield Veri Gözlem Paneli")
st.write("Veritabanı (Şifreli) ve Yönetici (Çözülmüş) görünümlerini yan yana karşılaştırın.")

# --- VERİ YÜKLEME ---
@st.cache_data
def load_full_data():
    with open("İstanbul.json", "r", encoding="utf-8") as f:
        return json.load(f)

full_data = load_full_data()

# --- SAYFALAMA DURUMU (Session State) ---
if 'page_number' not in st.session_state:
    st.session_state.page_number = 0

# --- KÜRESEL ARAMA ---
search_term = st.text_input("🔍 Tüm veri setinde ara (İlan ID, İsim, TC veya Mahalle)...", "")

# 1. Veriyi filtrele
filtered_data = []
for item in full_data:
    match_id = search_term in str(item.get("id", ""))
    match_name = search_term.lower() in str(item.get("host_name", "")).lower()
    match_tc = search_term in str(item.get("tc_kimlik_no", ""))
    match_neigh = search_term.lower() in str(item.get("neighbourhood", "")).lower()
    
    if not search_term or match_id or match_name or match_tc or match_neigh:
        filtered_data.append(item)

# 2. Sayfalama Hesaplamaları
items_per_page = 100
total_items = len(filtered_data)
total_pages = (total_items // items_per_page) + (1 if total_items % items_per_page > 0 else 0)

# Arama değişirse sayfayı başa al
if search_term and 'last_search' in st.session_state and st.session_state.last_search != search_term:
    st.session_state.page_number = 0
st.session_state.last_search = search_term

# 3. Mevcut Sayfadaki Veriyi Al
start_idx = st.session_state.page_number * items_per_page
end_idx = start_idx + items_per_page
current_page_data = filtered_data[start_idx:end_idx]

st.divider()

# --- İKİ SÜTUNLU GÖRÜNÜM (TABLOLAR) ---
col1, col2 = st.columns(2)

# SOL SÜTUN: VERİTABANI GÖRÜNÜMÜ (ŞİFRELİ)
with col1:
    st.error("🔒 Veritabanı Görünümü (Raw Data)")
    db_list = []
    for item in current_page_data:
        db_list.append({
            "İlan ID": item.get("id"),
            "Host Name (Symmetric)": encrypt_data(str(item.get("host_name", "Anonim"))),
            "Host ID (Symmetric)": encrypt_data(str(item.get("host_id", "0"))),
            "TC Kimlik (Symmetric)": encrypt_data(str(item.get("tc_kimlik_no", "Bilinmiyor"))),
            "License (SHA-256 Hash)": hash_data(str(item.get("license", "Yok"))),
            "Mahalle": item.get("neighbourhood")
        })
    st.dataframe(pd.DataFrame(db_list), use_container_width=True, height=600)

# SAĞ SÜTUN: YÖNETİCİ GÖRÜNÜMÜ (AÇIK METİN)
with col2:
    st.success("🔓 Yönetici Paneli (Clear Text)")
    admin_list = []
    for item in current_page_data:
        admin_list.append({
            "İlan ID": item.get("id"),
            "Host Name": item.get("host_name", "Anonim"),
            "Host ID": item.get("host_id", "0"),
            "TC Kimlik": item.get("tc_kimlik_no", "Bilinmiyor"),
            "License": str(item.get("license", "Yok")),
            "Mahalle": item.get("neighbourhood")
        })
    st.dataframe(pd.DataFrame(admin_list), use_container_width=True, height=600)

# --- SAYFALAMA KONTROLLERİ (TABLOLARIN ALTINDA) ---
st.divider()
st.write(f"Toplam **{total_items}** kayıt arasından **{start_idx} - {min(end_idx, total_items)}** arası gösteriliyor.")
st.write(f"Sayfa: **{st.session_state.page_number + 1} / {total_pages}**")

# Butonlar için sütunlar
c_btn1, c_btn2, c_btn3, _ = st.columns([1, 1, 1, 5])

with c_btn1:
    if st.button("⬅️ Geri") and st.session_state.page_number > 0:
        st.session_state.page_number -= 1
        st.rerun()

with c_btn2:
    if st.button("İleri ➡️") and st.session_state.page_number < total_pages - 1:
        st.session_state.page_number += 1
        st.rerun()

with c_btn3:
    if st.button("🏠 İlk Sayfa"):
        st.session_state.page_number = 0
        st.rerun()

st.markdown("---")
st.caption("© 2024 CyberShield - Güvenli Veri Operasyon Merkezi")