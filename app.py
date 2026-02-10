import streamlit as st
import pandas as pd
from logic import find_matching_resources
from logic import assign_pilot_to_project


pilots = pd.read_csv("pilot_roster.csv")

st.title("🚁 Drone Operations Coordinator Agent")
st.write("Ask about pilot availability or assign a project!")

user_input = st.text_input("Type your question:")

if user_input:

  
    if "available pilots" in user_input.lower():

        pilots = pd.read_csv("pilot_roster.csv")
        available = pilots[pilots["status"].str.lower() == "available"]

        st.write("Available pilots:")
        st.dataframe(available)

 
    elif "confirm assign" in user_input.lower():

        words = user_input.split()
        project_id = words[-1]

        message = assign_pilot_to_project(project_id)
        st.write(message)

 
    elif "assign" in user_input.lower():

        words = user_input.split()
        project_id = words[-1]

        result = find_matching_resources(project_id)

        if isinstance(result, str):
            st.write(result)

        else:
            st.subheader("Matching Pilots")
            st.dataframe(result["pilots"])

            st.subheader("Matching Drones")
            st.dataframe(result["drones"])

            if result["warnings"]:
                st.subheader("⚠️ Warnings")
                for w in result["warnings"]:
                    st.write(w)

    else:
        st.write("Try: 'available pilots', 'assign PRJ001', or 'confirm assign PRJ001'")
