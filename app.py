import streamlit as st
import os
from dotenv import load_dotenv
from summarizer import generate_meeting_summary

# jalar variables del archivo secreto .env para no subir la api key a github
load_dotenv()

st.title("Meeting Summarizer")
st.write("Upload your meeting transcript to generate an actionable executive report.")

my_key = os.getenv("GEMINI_API_KEY")

# validamos que la api key exista antes de hacer algo
if not my_key:
    st.write("Missing API Key in .env file")

file = st.file_uploader("Upload Transcript", type=['txt', 'vtt'])

# checamos que le den click al boton y que el usuario si haya subido el archivo
if st.button("Generate Summary"):
    if my_key and file:
        # extraigo el texto en crudo del txt o del vtt de zoom
        t = file.getvalue().decode("utf-8")
        st.write("Processing transcript...")
        
        # mando llamar a mi logica en el otro archivo python
        data = generate_meeting_summary(t, my_key)
        
        if "error" in data:
            st.error(data["error"])
        else:
            st.success("Success!")
            
            st.header("Executive Summary")
            st.write(data["executive_summary"])
            
            st.header("Key Decisions")
            # vamos iterando e imprimiendo las desiciones una por una
            for d in data["key_decisions"]:
                st.write("- " + d)
                
            st.header("Action Items")
            for tsk in data["action_items"]:
                row = "Task: " + str(tsk["task"]) + " | Assignee: " + str(tsk["assignee"]) + " | Due: " + str(tsk["deadline"])
                st.write(row)
                
            st.header("Sentiment Analysis")
            st.write(data["sentiment_analysis"])
            
            st.divider()
            st.subheader("📋 Export to Slack / Notion")
            
            # armando un string gigante sumando texto para emular markdown de slack
            text_slack = "**Executive Summary:**\n" + data["executive_summary"] + "\n\n"
            text_slack += "**Key Decisions:**\n"
            
            for d in data["key_decisions"]:
                text_slack += "- " + d + "\n"
                
            text_slack += "\n**Action Items:**\n"
            for tsk in data["action_items"]:
                text_slack += "- [ ] **" + str(tsk["assignee"]) + "**: " + str(tsk["task"]) + " (Due: " + str(tsk["deadline"]) + ")\n"
                
            # el st.code saca una cajita para que solo debas darle click en copy al final
            st.code(text_slack, language="markdown")
            
    else:
        st.write("Please upload a file and verify your API key.")
