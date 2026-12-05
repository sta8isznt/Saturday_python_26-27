import streamlit as st

# Πλευρικό μενού (Sidebar)
st.sidebar.header("Ρυθμίσεις")
epilogi = st.sidebar.selectbox("Διάλεξε μάθημα:", ["Μαθηματικά", "Πληροφορική", "Φυσική"])

# Χωρισμός σε δύο στήλες
col1, col2 = st.columns(2)

with col1:
    st.write(f"Επέλεξες: **{epilogi}**")

with col2:
    # Απλό γράφημα με μια λίστα αριθμών
    vathmoi = [15, 17, 16, 19, 20]
    st.line_chart(vathmoi)
    