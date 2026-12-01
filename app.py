import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import hmac
from moora import calculate_moora, DEFAULT_CRITERIA, sample_data

st.set_page_config(
    page_title="SPK Karyawan Terbaik - MOORA",
    page_icon="🏆",
    layout="wide"
)

# =========================================================
# LOGIN ADMIN
# Atur username dan password melalui Streamlit Cloud Secrets.
# Jangan menulis password langsung di file app.py.
# =========================================================
auth_config = st.secrets.get("auth", {})
ADMIN_USERNAME = str(auth_config.get("username", "Teguh"))
ADMIN_PASSWORD = str(auth_config.get("password", ""))

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if not st.session_state.authenticated:
    st.title("🔐 Login Admin")
    st.caption("Sistem Pendukung Keputusan Karyawan Terbaik — Metode MOORA")

    if not ADMIN_PASSWORD or ADMIN_PASSWORD == "GANTI_DENGAN_PASSWORD_KAMU":
        st.error(
            "Password admin belum diatur. Buka Streamlit Cloud → aplikasi → "
            "Settings → Secrets, lalu isi bagian [auth] sesuai petunjuk."
        )
    else:
        with st.form("admin_login"):
            username_input = st.text_input("Username")
            password_input = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Masuk", type="primary", use_container_width=True)

        if submitted:
            username_ok = hmac.compare_digest(username_input, ADMIN_USERNAME)
            password_ok = hmac.compare_digest(password_input, ADMIN_PASSWORD)

            if username_ok and password_ok:
                st.session_state.authenticated = True
                st.rerun()
            else:
                st.error("Username atau password salah.")

    st.stop()

# =========================================================
# DASHBOARD (hanya tampil setelah login berhasil)
# =========================================================
st.title("🏆 Sistem Pendukung Keputusan Karyawan Terbaik")
st.caption("Metode MOORA (Multi-Objective Optimization on the basis of Ratio Analysis)")

with st.sidebar:
    st.header("Admin")
    st.write(f"Login sebagai: **{ADMIN_USERNAME}**")
    if st.button("Keluar / Logout", use_container_width=True):
        st.session_state.authenticated = False
        st.rerun()

    st.divider()
    st.header("Pengaturan")
    st.write("Bobot awal sesuai rancangan proyek:")
    for c in DEFAULT_CRITERIA:
        st.write(f"- {c['name']}: {c['weight']*100:.0f}% ({c['type']})")
    st.info("C1–C4 menggunakan skala 1–100. C5 adalah jumlah hari tidak hadir.")

if "data" not in st.session_state:
    st.session_state.data = sample_data()

tab1, tab2, tab3 = st.tabs([
    "📋 Data Penilaian",
    "🧮 Perhitungan MOORA",
    "📊 Hasil & Laporan"
])

with tab1:
    st.subheader("Data alternatif dan penilaian")
    st.write("Ubah data contoh di bawah atau masukkan data karyawan sebenarnya.")
    edited = st.data_editor(
        st.session_state.data,
        num_rows="dynamic",
        use_container_width=True,
        column_config={
            "Nama Karyawan": st.column_config.TextColumn(required=True),
            "Kedisiplinan": st.column_config.NumberColumn(min_value=1, max_value=100, step=1),
            "Kinerja Kerja": st.column_config.NumberColumn(min_value=1, max_value=100, step=1),
            "Tanggung Jawab": st.column_config.NumberColumn(min_value=1, max_value=100, step=1),
            "Kerja Sama": st.column_config.NumberColumn(min_value=1, max_value=100, step=1),
            "Ketidakhadiran": st.column_config.NumberColumn(min_value=0, step=1),
        },
        key="employee_editor",
    )
    st.session_state.data = edited
    c1, c2 = st.columns(2)
    with c1:
        uploaded = st.file_uploader("Impor data CSV", type=["csv"])
        if uploaded is not None:
            try:
                imported = pd.read_csv(uploaded)
                required = list(sample_data().columns)
                if all(col in imported.columns for col in required):
                    st.session_state.data = imported[required]
                    st.success("Data CSV berhasil dimuat. Buka kembali tab ini bila tabel belum diperbarui.")
                else:
                    st.error("Kolom CSV belum sesuai. Gunakan template CSV yang dapat diunduh.")
            except Exception as e:
                st.error(f"CSV tidak dapat dibaca: {e}")
    with c2:
        st.download_button(
            "⬇️ Unduh template/data CSV",
            data=st.session_state.data.to_csv(index=False).encode("utf-8"),
            file_name="data_karyawan.csv",
            mime="text/csv",
            use_container_width=True,
        )

with tab2:
    st.subheader("Proses perhitungan")
    st.write("Bobot dan jenis atribut mengikuti rancangan awal. Perubahan bobot dapat dilakukan pada file `moora.py`.")
    if st.button("▶️ Hitung MOORA", type="primary"):
        try:
            ranking, normalized, weighted = calculate_moora(st.session_state.data)
            st.session_state.ranking = ranking
            st.session_state.normalized = normalized
            st.session_state.weighted = weighted
            st.success("Perhitungan MOORA berhasil.")
        except Exception as e:
            st.error(str(e))

    if "ranking" in st.session_state:
        st.markdown("**Matriks normalisasi**")
        st.dataframe(st.session_state.normalized.round(5), use_container_width=True)
        st.markdown("**Matriks normalisasi terbobot**")
        st.dataframe(st.session_state.weighted.round(5), use_container_width=True)
        st.markdown("**Nilai optimasi dan peringkat**")
        st.dataframe(st.session_state.ranking.round(5), use_container_width=True)

with tab3:
    st.subheader("Hasil pemilihan karyawan terbaik")
    if "ranking" not in st.session_state:
        st.info("Silakan buka tab Perhitungan MOORA dan tekan tombol Hitung MOORA.")
    else:
        result = st.session_state.ranking
        winner = result.iloc[0]
        a, b, c = st.columns(3)
        a.metric("Karyawan terbaik", winner["Nama Karyawan"])
        b.metric("Nilai MOORA", f'{winner["Nilai MOORA"]:.5f}')
        c.metric("Jumlah alternatif", len(result))
        st.dataframe(result, use_container_width=True, hide_index=True)

        fig, ax = plt.subplots()
        ax.bar(result["Nama Karyawan"], result["Nilai MOORA"])
        ax.set_title("Perangkingan Karyawan Berdasarkan Nilai MOORA")
        ax.set_xlabel("Nama Karyawan")
        ax.set_ylabel("Nilai MOORA")
        ax.tick_params(axis="x", rotation=25)
        fig.tight_layout()
        st.pyplot(fig)

        st.download_button(
            "⬇️ Unduh hasil perangkingan",
            data=result.to_csv(index=False).encode("utf-8"),
            file_name="hasil_perangkingan_moora.csv",
            mime="text/csv",
        )
        st.caption(
            "Hasil ini merupakan keputusan berdasarkan data dan bobot yang dimasukkan. "
            "Validasi data penilaian sebelum menetapkan keputusan resmi."
        )
