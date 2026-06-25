import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# =====================================================
# AGENTIC AI BUDGET PLANNER
# =====================================================

class BudgetPlannerAgent:

    def __init__(self, income, saving_target, expenses):
        self.income = income
        self.saving_target = saving_target
        self.expenses = expenses

    # =================================================
    # REASON
    # =================================================
    def reason(self):

        total_expense = sum(
            self.expenses.values()
        )

        remaining_money = (
            self.income -
            total_expense
        )

        saving_progress = (
            remaining_money /
            self.saving_target * 100
            if self.saving_target > 0
            else 100
        )

        return {
            "total_expense": total_expense,
            "remaining_money": remaining_money,
            "saving_progress": saving_progress
        }

    # =================================================
    # PLAN
    # =================================================
    def plan(self, analysis):

        remaining = analysis[
            "remaining_money"
        ]

        if remaining < 0:

            return (
                "Kurangi pengeluaran "
                "terbesar minimal 20%."
            )

        elif remaining < self.saving_target:

            return (
                "Kurangi pengeluaran "
                "hiburan dan belanja."
            )

        else:

            return (
                "Alokasikan surplus dana "
                "ke tabungan atau investasi."
            )

    # =================================================
    # DECIDE
    # =================================================
    def decide(self, analysis):

        remaining = analysis[
            "remaining_money"
        ]

        if remaining < 0:

            return {
                "status": "KRITIS",
                "message":
                "Pengeluaran melebihi pendapatan."
            }

        elif remaining < self.saving_target:

            return {
                "status":
                "PERLU PENGHEMATAN",
                "message":
                "Target tabungan belum tercapai."
            }

        else:

            return {
                "status": "SEHAT",
                "message":
                "Keuangan dalam kondisi baik."
            }

    # =================================================
    # ACT
    # =================================================
    def act(self, analysis, decision):

        if decision["status"] == "KRITIS":

            kategori_terbesar = max(
                self.expenses,
                key=self.expenses.get
            )

            return (
                f"Kurangi pengeluaran pada "
                f"kategori '{kategori_terbesar}' "
                f"karena merupakan pengeluaran terbesar."
            )

        elif decision["status"] == "PERLU PENGHEMATAN":

            return (
                "Kurangi pengeluaran hiburan "
                "dan belanja yang tidak penting."
            )

        else:

            return (
                "Tambahkan dana ke investasi "
                "atau tabungan jangka panjang."
            )

    # =================================================
    # LEARN
    # =================================================
    def learn(self, analysis):

        total_expense = (
            analysis["total_expense"]
        )

        kategori_terbesar = max(
            self.expenses,
            key=self.expenses.get
        )

        persentase = (
            self.expenses[
                kategori_terbesar
            ]
            / total_expense
        ) * 100

        return {
            "kategori_boros":
            kategori_terbesar,

            "persentase":
            persentase
        }


# =====================================================
# STREAMLIT PAGE
# =====================================================

st.set_page_config(
    page_title="Budget Planner Agentic AI",
    page_icon="💰",
    layout="wide"
)

st.title("💰 Budget Planner Agentic AI")

st.write("""
Sistem Agentic AI yang membantu pengguna
menganalisis kondisi keuangan, membuat
rencana penghematan, serta memberikan
rekomendasi secara otomatis.
""")

# =====================================================
# SIDEBAR INPUT
# =====================================================

st.sidebar.header("📥 Input Data Keuangan")

income = st.sidebar.number_input(
    "Pendapatan Bulanan (Rp)",
    min_value=0,
    value=3000000
)

saving_target = st.sidebar.number_input(
    "Target Tabungan (Rp)",
    min_value=0,
    value=1000000
)

st.sidebar.subheader("Pengeluaran")

makan = st.sidebar.number_input(
    "Makan",
    min_value=0,
    value=1000000
)

transportasi = st.sidebar.number_input(
    "Transportasi",
    min_value=0,
    value=300000
)

hiburan = st.sidebar.number_input(
    "Hiburan",
    min_value=0,
    value=500000
)

belanja = st.sidebar.number_input(
    "Belanja",
    min_value=0,
    value=200000
)

expenses = {
    "Makan": makan,
    "Transportasi": transportasi,
    "Hiburan": hiburan,
    "Belanja": belanja
}

# =====================================================
# ANALISIS
# =====================================================

if st.button("🔍 Analisis Keuangan"):

    agent = BudgetPlannerAgent(
        income,
        saving_target,
        expenses
    )

    analysis = agent.reason()

    plan = agent.plan(
        analysis
    )

    decision = agent.decide(
        analysis
    )

    recommendation = agent.act(
        analysis,
        decision
    )

    learning = agent.learn(
        analysis
    )

    # =================================================
    # DASHBOARD KPI
    # =================================================

    st.header("📊 Dashboard Keuangan")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Pendapatan",
            f"Rp {income:,.0f}"
        )

    with col2:
        st.metric(
            "Pengeluaran",
            f"Rp {analysis['total_expense']:,.0f}"
        )

    with col3:
        st.metric(
            "Sisa Dana",
            f"Rp {analysis['remaining_money']:,.0f}"
        )

    # =================================================
    # STATUS
    # =================================================

    if decision["status"] == "SEHAT":

        st.success(
            f"✅ {decision['status']}"
        )

    elif decision["status"] == "PERLU PENGHEMATAN":

        st.warning(
            f"⚠️ {decision['status']}"
        )

    else:

        st.error(
            f"❌ {decision['status']}"
        )

    st.write(
        f"**Keterangan:** "
        f"{decision['message']}"
    )

    # =================================================
    # PLAN
    # =================================================

    st.subheader(
        "📋 Rencana Agent"
    )

    st.info(plan)

    # =================================================
    # REKOMENDASI
    # =================================================

    st.subheader(
        "🤖 Rekomendasi Agent"
    )

    st.success(
        recommendation
    )

    # =================================================
    # LEARNING
    # =================================================

    st.subheader(
        "🧠 Pembelajaran Agent"
    )

    st.write(
        f"Kategori pengeluaran terbesar: "
        f"**{learning['kategori_boros']}**"
    )

    st.write(
        f"Kontribusi terhadap total pengeluaran: "
        f"**{learning['persentase']:.2f}%**"
    )

    # =================================================
    # PROGRESS TARGET TABUNGAN
    # =================================================

    st.subheader(
        "🎯 Progress Target Tabungan"
    )

    progress = min(
        max(
            analysis[
                "saving_progress"
            ] / 100,
            0
        ),
        1
    )

    st.progress(progress)

    st.write(
        f"{analysis['saving_progress']:.1f}% "
        f"dari target tabungan"
    )

    # =================================================
    # DATAFRAME
    # =================================================

    st.subheader(
        "📑 Rincian Pengeluaran"
    )

    df = pd.DataFrame(
        list(expenses.items()),
        columns=[
            "Kategori",
            "Jumlah (Rp)"
        ]
    )

    st.dataframe(
        df,
        use_container_width=True
    )

    # =================================================
    # VISUALISASI
    # =================================================

    col_chart1, col_chart2 = st.columns(2)

    # PIE CHART

    with col_chart1:

        st.subheader(
            "🥧 Distribusi Pengeluaran"
        )

        fig1, ax1 = plt.subplots()

        ax1.pie(
            expenses.values(),
            labels=expenses.keys(),
            autopct="%1.1f%%"
        )

        ax1.axis("equal")

        st.pyplot(fig1)

    # BAR CHART

    with col_chart2:

        st.subheader(
            "📊 Pengeluaran per Kategori"
        )

        fig2, ax2 = plt.subplots()

        ax2.bar(
            expenses.keys(),
            expenses.values()
        )

        ax2.set_ylabel(
            "Jumlah (Rp)"
        )

        ax2.set_xlabel(
            "Kategori"
        )

        st.pyplot(fig2)

    # =================================================
    # SIMULASI PENGHEMATAN
    # =================================================

    st.subheader(
        "💡 Simulasi Penghematan"
    )

    simulasi = pd.DataFrame({
        "Penghematan":
        ["10%", "20%", "30%"],

        "Sisa Dana": [
            analysis["remaining_money"]
            + analysis["total_expense"] * 0.10,

            analysis["remaining_money"]
            + analysis["total_expense"] * 0.20,

            analysis["remaining_money"]
            + analysis["total_expense"] * 0.30
        ]
    })

    st.dataframe(
        simulasi,
        use_container_width=True
    )