import streamlit as st
from helper import get_url_parameters, make_csv_file



st.title("Enter URL:")
url = st.text_input("Enter URL")

parameters = get_url_parameters(url)
if "resort" in parameters:
    if len(parameters['resort']) > 0:
        resort_id = parameters['resort'][0]
        with st.spinner("Processing..."):
            csv_file_path, status = make_csv_file(resort_id)
            if(status == "error"):
                st.write(csv_file_path)
            else:
                with open(csv_file_path, 'rb') as file:
                    st.download_button(
                        label="Download CSV",
                        data=file,
                        file_name=resort_id+'.csv',
                        mime='text/csv'
                    )
    else:
        st.write("Resort ID is empty or invalid")
elif url == "":
    st.write("Please enter url")
else:
    st.write("Resort ID not found in the url")


