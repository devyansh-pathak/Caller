import streamlit as st

def home_screen_layout():
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Zen+Dots&display=swap');
        .stApp{
            background: black !important;
        }
        h1{
            color:white !important;
            font-family: "Zen Dots", sans-serif !important;
            text-align:center !important ;
        }
        h3{
            color : #1F51FF !important;
            font-family: "Zen Dots", sans-serif !important;
            text-align:center !important ;
        }
        p {
            color:white !important;
            font-size:16px !important; 
            font-family:monospace !important;
        }
        button[kind="secondary"]{
            background-color: #FFA94D !important;
            color : white !important ;

        }
        button[kind="tertiary"]{
            background-color: #9575CD !important;
            color : white !important ;
            
        }
    </style>
    """ ,unsafe_allow_html=True)