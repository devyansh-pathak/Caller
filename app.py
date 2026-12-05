import streamlit as st
from data import Table , extract
from ui import home_screen_layout


def main():
    st.set_page_config(layout="wide", page_title="Call it...")
    home_screen_layout()
    st.title("Call it...")
    st.subheader("Your contacts. Your phone. One dashboard.")
    uploaded_file=st.file_uploader("Upload a CSV file",type=["csv"])
    if uploaded_file:
        Table(uploaded_file)
        st.caption("** Please download file before turning off the page or the data may not be saved ")
        uploaded_file.seek(0)
        if st.button("Extract Data ⬇️",type="primary"):
            extract(uploaded_file)
main()