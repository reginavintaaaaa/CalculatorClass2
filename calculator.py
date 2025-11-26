# kalkulator.py
import streamlit as st
import traceback

def main():
    st.set_page_config(page_title="Kalkulator Sederhana", layout="centered")
    st.title("Kalkulator Sederhana 🧮")

    # Gunakan form agar input hanya diproses saat tombol ditekan
    with st.form(key="form_kalkulator"):
        angka1 = st.number_input("Masukkan angka pertama:", value=0.0, format="%.10f")
        angka2 = st.number_input("Masukkan angka kedua:", value=0.0, format="%.10f")
        operasi = st.selectbox("Pilih operasi:", ("Tambah (+)", "Kurang (-)", "Kali (×)", "Bagi (÷)"))
        submit = st.form_submit_button("Hitung")

    if submit:
        try:
            if operasi == "Tambah (+)":
                hasil = angka1 + angka2
            elif operasi == "Kurang (-)":
                hasil = angka1 - angka2
            elif operasi == "Kali (×)":
                hasil = angka1 * angka2
            elif operasi == "Bagi (÷)":
                if angka2 == 0:
                    st.error("Error: Pembagian dengan nol tidak diperbolehkan.")
                    return
                hasil = angka1 / angka2
            else:
                st.error("Operasi tidak dikenali.")
                return

            # Tampilkan hasil dengan format rapi
            st.success(f"Hasil: {hasil}")
            with st.expander("Detail perhitungan"):
                st.write(f"{angka1} {op_symbol(operasi)} {angka2} = {hasil}")

        except Exception as e:
            st.error("Terjadi error saat melakukan perhitungan. Lihat detail di bawah.")
            st.code(traceback.format_exc())

def op_symbol(operasi_str):
    return {
        "Tambah (+)": "+",
        "Kurang (-)": "-",
        "Kali (×)": "×",
        "Bagi (÷)": "÷"
    }.get(operasi_str, "?")

if __name__ == "__main__":
    main()
