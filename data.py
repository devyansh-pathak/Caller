import pandas as pd
import streamlit as st
from call import make_call,msg
import time

def Table(csv):
    with st.spinner("Uploading....."):
        df=pd.read_csv(csv)
        df = df[["Name", "Contact"]]
        df = df.dropna(subset=["Name", "Contact"])
        df = df.reset_index(drop=True)
    h1, h2, h3 ,h4, h5,h6 = st.columns([1.8, 1.6, 1, 3, 2,1])
    with h1:
        st.markdown("**Name**")
    with h2:
        st.markdown("**Contact**")
    with h3:
        st.markdown("**Action**")
    with h4:
        st.markdown("**Status**")
    with h5:
        st.markdown("**Remarks**")
    with h6:
        st.markdown("**Whatsapp**")
    st.divider()
    for idx,row in df.iterrows():
        col1,col2,col3,col4,col5,col6= st.columns([1.8, 1.6, 1, 3, 2,1])
        with col1:
            st.write(row["Name"])
        with col2:
            st.write(row["Contact"])
        with col3:
            if "call_status" not in st.session_state:
                st.session_state.call_status={}
            if idx not in st.session_state.call_status:
                st.session_state.call_status[idx] = "Pending"
            if st.button("call📱",key=f"call_{idx}",type="primary"):
                success , error = make_call(row["Contact"])
                if success :
                    st.toast(f"😁 Successfully made the call to {row["Name"]}")
                    st.session_state.call_status[idx]="Called"
                else:
                    st.error(f"Error{error}")
                    st.session_state.call_status[idx]="error"
        with col4:
            if "button" not in st.session_state:
                st.session_state.button={}
            if idx not in st.session_state.button:
                st.session_state.button[idx]=None 
            a,b= st.columns(2)
            with a:
                if st.button("Follow up 📌",key=f"fu_{idx}",type="secondary"):
                    st.session_state.button[idx]="follow up"
            with b:
                if st.button("Not Intrested ❌",key=f"ni_{idx}",type="tertiary"):
                    st.session_state.button[idx]="not intrested"
            if st.session_state.button[idx]=="not intrested":
                st.write("Not Intrested")
            elif st.session_state.button[idx]=="follow up":
                st.write("Follow Up")
        with col5:
            if "remarks" not in st.session_state:
                st.session_state.remarks={}
            if idx not in st.session_state.remarks:
                st.session_state.remarks[idx]=None
            remarks = st.text_input("Remarks",placeholder="Remarks",value="",key=f"rem_{idx}")
            if remarks:
                st.session_state.remarks[idx]=remarks
                st.write(remarks)
        with col6:
            if "message_status" not in st.session_state:
                st.session_state.message_status={}
            if idx not in st.session_state.message_status:
                st.session_state.message_status[idx] = "Pending"
            if st.button("message📱",key=f"msg_{idx}",type="primary"):
                success , error = msg(row["Contact"])
                if success :
                    st.toast(f"😁 Successfully sent the message to {row["Name"]}")
                    st.session_state.message_status[idx]="messaged"
                else:
                    st.error(f"Error{error}")
                    st.session_state.message_status[idx]="error"

        st.divider()
    


def extract(csv):
    df=pd.read_csv(csv)
    df = df[["Name", "Contact"]]
    df = df.dropna(subset=["Name", "Contact"])
    df = df.reset_index(drop=True)
    extracted=[]
    for idx , row in df.iterrows():
        extracted.append(
            {
                "Name":row["Name"],
                "Contact":row["Contact"],
                "Call_status":st.session_state.call_status.get(idx,"Pending"),
                "Active_status":st.session_state.button.get(idx),
                "Remarks":st.session_state.remarks.get(idx)
            }
        )
    extracted_df=pd.DataFrame(extracted)
    extracted_csv=extracted_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Download CSV 📩", data=extracted_csv, file_name=f"call_log_{time.ctime()}",mime="text/csv",type="tertiary"
    )