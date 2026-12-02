
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import hmac

from moora import calculate_moora, DEFAULT_CRITERIA, sample_data

# =====================================================
# KONFIGURASI WEBSITE
# =====================================================

st.set_page_config(
    page_title="SPK MOORA | Penilaian Karyawan Terbaik",
    page_icon="🏆",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# DESAIN WEBSITE
# =====================================================

st.markdown("""
<style>

/* Background */
.stApp {
    background-color: #F4F7FB;
}

/* Hilangkan dekorasi Streamlit */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}

/* Header */
.main-header {
    background: linear-gradient(120deg, #123451, #2878B9);
    padding: 27px 32px;
    border-radius: 15px;
    color: white;
    margin-bottom: 25px;
    box-shadow: 0 5px 18px rgba(18,52,81,0.12);
}

.main-header h1 {
    color: white;
    font-size: 29px;
    margin: 0;
}

.main-header p {
    color: #DCEBFA;
    margin-top: 8px;
    margin-bottom: 0;
}

/* Logo */
.logo-box {
    background: linear-gradient(135deg, #164E83, #2878B9);
    width: 75px;
    height: 75px;
    border-radius: 18px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 39px;
    color: white;
    margin: auto;
    box-shadow: 0 5px 15px rgba(22,78,131,0.2);
}

/* Login */
.login-title {
    text-align: center;
    color: #164E83;
    font-size: 30px;
    font-weight: 800;
    margin-top: 12px;
}

.login-subtitle {
    text-align: center;
    color: #64748B;
    font-size: 14px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #123451;
}

section[data-testid="stSidebar"] * {
    color: white;
}

section[data-testid="stSidebar"] .stButton button {
    background-color: #2878B9;
    color: white;
    border: none;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 10px;
}

.stTabs [data-baseweb="tab"] {
    background-color: white;
    border-radius: 8px;
    padding: 12px 18px;
}

/* Buttons */
.stButton button,
.stDownloadButton button {
    border-radius: 8px;
    font-weight: 600;
}

/* Metrics */
[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 2px 8px rgba(0,0,0,0.03);
}

/* Footer */
.footer {
    text-align: center;
    color: #64748B;
    padding: 20px;
    font-size: 12px;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# IDENTITAS ADMIN
# =====================================================

auth_config = st.secrets.get("auth", {})

ADMIN_USERNAME = str(
    auth_config.get("username", "Teguh")
)

ADMIN_PASSWORD = str(
    auth_config.get("password", "")
)

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False


# =====================================================
# HALAMAN LOGIN
# =====================================================

if not st.session_state.authenticated:

    left, center, right = st.columns([1, 1.5, 1])

    with center:

        st.write("")
        st.write("")

        st.markdown("""
        <div style="text-align:center;">
            <div class="logo-box">🏆</div>
            <div class="login-title">SPK MOORA</div>
            <div style="
                color:#164E83;
                font-size:16px;
                font-weight:600;
                text-align:center;">
                Sistem Penilaian Karyawan Terbaik
            </div>
            <div class="login-subtitle">
                Sistem Pendukung Keputusan Berbasis Metode MOORA
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.write("")
        st.write("")

        with st.container(border=True):

            st.markdown(
                "<h3 style='text-align:center;color:#164E83;'>"
                "Selamat Datang Kembali</h3>",
                unsafe_allow_html=True
            )

            st.caption(
                "Silakan masuk menggunakan akun administrator."
            )

            if (
                not ADMIN_PASSWORD
                or ADMIN_PASSWORD == "GANTI_DENGAN_PASSWORD_KAMU"
            ):
                st.error(
                    "Password admin belum diatur. "
                    "Buka Streamlit Cloud → Settings → Secrets "
                    "dan isi konfigurasi [auth]."
                )

            else:

                with st.form("admin_login"):

                    username_input = st.text_input(
                        "Username",
                        placeholder="Masukkan username"
                    )

                    password_input = st.text_input(
                        "Password",
                        type="password",
                        placeholder="Masukkan password"
                    )

                    submitted = st.form_submit_button(
                        "MASUK KE SISTEM",
                        type="primary",
                        use_container_width=True
                    )

                if submitted:

                    username_ok = hmac.compare_digest(
                        username_input,
                        ADMIN_USERNAME
                    )

                    password_ok = hmac.compare_digest(
                        password_input,
                        ADMIN_PASSWORD
                    )

                    if username_ok and password_ok:

                        st.session_state.authenticated = True
                        st.rerun()

                    else:
                        st.error(
                            "Username atau password salah."
                        )

        st.markdown("""
        <div class="footer">
            © 2026 SPK MOORA |
            Sistem Penilaian Karyawan Terbaik
            <br>
            Penilaian Objektif, Keputusan Lebih Tepat.
        </div>
        """, unsafe_allow_html=True)

    st.stop()


# =====================================================
# DASHBOARD SETELAH LOGIN
# =====================================================

if "data" not in st.session_state:
    st.session_state.data = sample_data()


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.markdown("""
    <div style="text-align:center;padding:15px 0 20px;">
        <div style="font-size:43px;">🏆</div>
        <div style="
            font-size:23px;
            font-weight:800;
            color:white;">
            SPK MOORA
        </div>
        <div style="
            font-size:11px;
            color:#C5D9EC;">
            PENILAIAN KARYAWAN TERBAIK
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### ADMINISTRATOR")

    st.write(f"👤 {ADMIN_USERNAME}")

    if st.button(
        "🚪 Keluar / Logout",
        use_container_width=True
    ):

        st.session_state.authenticated = False
        st.rerun()

    st.divider()

    st.markdown("### ⚙️ Pengaturan")

    st.caption("Bobot kriteria penilaian")

    for c in DEFAULT_CRITERIA:

        st.write(
            f"**{c['name']}**  \n"
            f"{c['weight']*100:.0f}% · {c['type']}"
        )

    st.info(
        "C1–C4 menggunakan skala 1–100. "
        "C5 merupakan jumlah hari tidak hadir."
    )


# =====================================================
# HEADER DASHBOARD
# =====================================================

st.markdown("""
<div class="main-header">
    <h1>Dashboard SPK MOORA</h1>
    <p>
        Sistem Pendukung Keputusan Penilaian Karyawan Terbaik
        menggunakan metode Multi-Objective Optimization
        on the Basis of Ratio Analysis.
    </p>
</div>
""", unsafe_allow_html=True)


# =====================================================
# RINGKASAN DASHBOARD
# =====================================================

data = st.session_state.data

total_karyawan = len(data)

jumlah_kriteria = len(DEFAULT_CRITERIA)

col1, col2, col3 = st.columns(3)

col1.metric(
    "👥 Total Karyawan",
    total_karyawan
)

col2.metric(
    "📋 Jumlah Kriteria",
    jumlah_kriteria
)

if "ranking" in st.session_state:

    col3.metric(
        "🏆 Status Perhitungan",
        "Selesai"
    )

else:

    col3.metric(
        "🧮 Status Perhitungan",
        "Belum dihitung"
    )

st.write("")


# =====================================================
# MENU UTAMA
# =====================================================

tab1, tab2, tab3 = st.tabs([
    "📋 Data Karyawan",
    "🧮 Perhitungan MOORA",
    "🏆 Hasil & Laporan"
])


# =====================================================
# TAB 1 - DATA KARYAWAN
# =====================================================

with tab1:

    st.subheader("Manajemen Data Karyawan")

    st.caption(
        "Kelola alternatif dan masukkan nilai setiap kriteria."
    )

    edited = st.data_editor(
        st.session_state.data,
        num_rows="dynamic",
        use_container_width=True,
        column_config={

            "Nama Karyawan":
                st.column_config.TextColumn(
                    "Nama Karyawan",
                    required=True
                ),

            "Kedisiplinan":
                st.column_config.NumberColumn(
                    "Kedisiplinan",
                    min_value=1,
                    max_value=100,
                    step=1
                ),

            "Kinerja Kerja":
                st.column_config.NumberColumn(
                    "Kinerja Kerja",
                    min_value=1,
                    max_value=100,
                    step=1
                ),

            "Tanggung Jawab":
                st.column_config.NumberColumn(
                    "Tanggung Jawab",
                    min_value=1,
                    max_value=100,
                    step=1
                ),

            "Kerja Sama":
                st.column_config.NumberColumn(
                    "Kerja Sama",
                    min_value=1,
                    max_value=100,
                    step=1
                ),

            "Ketidakhadiran":
                st.column_config.NumberColumn(
                    "Ketidakhadiran",
                    min_value=0,
                    step=1
                ),
        },
        key="employee_editor"
    )

    st.session_state.data = edited

    st.write("")

    c1, c2 = st.columns(2)

    with c1:

        uploaded = st.file_uploader(
            "📂 Impor data karyawan CSV",
            type=["csv"]
        )

        if uploaded is not None:

            try:

                imported = pd.read_csv(uploaded)

                required = list(sample_data().columns)

                if all(col in imported.columns for col in required):

                    st.session_state.data = imported[required]

                    st.success(
                        "Data CSV berhasil dimuat. "
                        "Buka kembali tab Data Karyawan."
                    )

                else:

                    st.error(
                        "Format kolom CSV belum sesuai."
                    )

            except Exception as e:

                st.error(f"CSV tidak dapat dibaca: {e}")

    with c2:

        st.download_button(
            "⬇️ Unduh Template / Data CSV",
            data=st.session_state.data.to_csv(
                index=False
            ).encode("utf-8"),
            file_name="data_karyawan.csv",
            mime="text/csv",
            use_container_width=True
        )


# =====================================================
# TAB 2 - PERHITUNGAN MOORA
# =====================================================

with tab2:

    st.subheader("Proses Perhitungan Metode MOORA")

    st.caption(
        "Menghitung matriks normalisasi, "
        "normalisasi terbobot, dan nilai optimasi."
    )

    if st.button(
        "▶️ MULAI PERHITUNGAN MOORA",
        type="primary",
        use_container_width=True
    ):

        try:

            ranking, normalized, weighted = calculate_moora(
                st.session_state.data
            )

            st.session_state.ranking = ranking
            st.session_state.normalized = normalized
            st.session_state.weighted = weighted

            st.success(
                "Perhitungan MOORA berhasil dilakukan."
            )

        except Exception as e:

            st.error(str(e))

    if "ranking" in st.session_state:

        st.divider()

        st.markdown("### 1. Matriks Normalisasi")

        st.dataframe(
            st.session_state.normalized.round(5),
            use_container_width=True
        )

        st.markdown("### 2. Matriks Normalisasi Terbobot")

        st.dataframe(
            st.session_state.weighted.round(5),
            use_container_width=True
        )

        st.markdown("### 3. Nilai Optimasi dan Ranking")

        st.dataframe(
            st.session_state.ranking.round(5),
            use_container_width=True
        )


# =====================================================
# TAB 3 - HASIL DAN LAPORAN
# =====================================================

with tab3:

    st.subheader("Hasil Pemilihan Karyawan Terbaik")

    if "ranking" not in st.session_state:

        st.info(
            "Silakan lakukan perhitungan terlebih dahulu "
            "pada menu Perhitungan MOORA."
        )

    else:

        result = st.session_state.ranking

        winner = result.iloc[0]

        st.markdown("""
        <div style="
            background:linear-gradient(120deg,#164E83,#2878B9);
            padding:22px;
            border-radius:13px;
            color:white;
            margin-bottom:20px;">
            <div style="font-size:14px;color:#DCEBFA;">
                🏆 KARYAWAN TERBAIK
            </div>
            <div style="
                font-size:27px;
                font-weight:800;
                margin-top:7px;">
        """ + str(winner["Nama Karyawan"]) + """
            </div>
            <div style="color:#DCEBFA;font-size:13px;">
                Berdasarkan hasil perhitungan metode MOORA
            </div>
        </div>
        """, unsafe_allow_html=True)

        a, b, c = st.columns(3)

        a.metric(
            "🏆 Karyawan Terbaik",
            winner["Nama Karyawan"]
        )

        b.metric(
            "📊 Nilai MOORA",
            f'{winner["Nilai MOORA"]:.5f}'
        )

        c.metric(
            "👥 Jumlah Alternatif",
            len(result)
        )

        st.divider()

        st.markdown("### 📋 Tabel Perangkingan")

        st.dataframe(
            result.round(5),
            use_container_width=True,
            hide_index=True
        )

        st.markdown("### 📊 Grafik Perangkingan")

        fig, ax = plt.subplots(figsize=(10, 4))

        ax.bar(
            result["Nama Karyawan"],
            result["Nilai MOORA"]
        )

        ax.set_title(
            "Perangkingan Karyawan Berdasarkan Nilai MOORA"
        )

        ax.set_xlabel("Nama Karyawan")
        ax.set_ylabel("Nilai MOORA")

        ax.tick_params(
            axis="x",
            rotation=25
        )

        fig.tight_layout()

        st.pyplot(fig)

        plt.close(fig)

        st.divider()

        st.download_button(
            "⬇️ UNDUH HASIL PERANGKINGAN",
            data=result.to_csv(
                index=False
            ).encode("utf-8"),
            file_name="hasil_perangkingan_moora.csv",
            mime="text/csv",
            use_container_width=True
        )

        st.caption(
            "Hasil merupakan keputusan berdasarkan data "
            "dan bobot kriteria yang dimasukkan. "
            "Validasi data sebelum menetapkan keputusan resmi."
        )


# =====================================================
# FOOTER
# =====================================================

st.markdown("""
<div class="footer">
    <b>SPK MOORA</b><br>
    Sistem Penilaian Karyawan Terbaik<br>
    © 2026 · Penilaian Objektif, Keputusan Lebih Tepat.
</div>
""", unsafe_allow_html=True)
