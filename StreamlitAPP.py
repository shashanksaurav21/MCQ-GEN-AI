import os
import json
import traceback
import pandas as pd
from dotenv import load_dotenv
from src.mcqgenerator.utils import read_file,get_table_data
import streamlit as st
from src.mcqgenerator.MCQGenerator import generate_evaluate_chain
from src.mcqgenerator.logger import logging
from langchain_community.callbacks import get_openai_callback


with open('C:\\Users\\shash\\Desktop\\Git-projects\\MCQ-GEN-AI\\Response.json','r') as file:
    RESPONSE_JSON= json.load(file)

with st.form("user_inputs"):
    upload_file=st.file_uploader("Upload a PDF ot text file")

    mcq_count=st.number_input("Number of MCQs",min_value=1,max_value=50,value=5)

    subject=st.text_input("Input Subject",max_chars=20)

    tone=st.text_input("Complexity level of questions",max_chars=20,placeholder="easy, medium, hard")

    button=st.form_submit_button("Generate Quiz")

    if button and upload_file is not None and mcq_count and subject and tone:
        with st.spinner("Generating Quizes...."):
            try:
                text=read_file(upload_file)

                with get_openai_callback() as cb:
                    response=generate_evaluate_chain({"text": text,"number": mcq_count,"subject": subject,"tone": tone,"response_json": json.dumps(RESPONSE_JSON)}) 

            except Exception as e:
                traceback.print_exception(type(e), e, e.__traceback__)
                st.error(str(e))

            else:
                print(f"Total Tokens: {cb.total_tokens}")
                print(f"Prompt Tokens: {cb.prompt_tokens}")
                print(f"Completion Tokens: {cb.completion_tokens}")
                print(f"Total Cost (USD): ${cb.total_cost}")
                if isinstance(response, dict):
                    quiz=response.get("quiz", None)
                    if quiz is not None:
                        table_data=get_table_data(quiz)
                        if table_data is not None:
                            df=pd.DataFrame(table_data)
                            df.index=df.index+1
                            st.table(df)

                            st.text_area(label="Quiz Evaluation and Review", value=response.get("review", "No review available"), height=200)

                        else:
                            st.error("Error processing quiz data for display.")
                else:
                    st.write(response)
                