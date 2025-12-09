import os
import streamlit as st
from pathlib import Path
from langchain.agents import create_sql_agent
from langchain.sql_database import SQLDatabase

from langchain.agents.agent_types import AgentType
from langchain_community.callbacks import StreamlitCallbackHandler
from langchain_community.agent_toolkits import SQLDatabaseToolkit
from sqlalchemy import create_engine

import sqlite3
from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()

st.set_page_config(page_title="Chat with SQL DB")
st.title("Chat with SQL DB")

LOCALDB="USE_LOCALDB"
db_uri=LOCALDB
api_key=os.getenv("GROQ_API_KEY")
llm=ChatGroq(api_key=api_key,model="llama-3.3-70b-versatile")

@st.cache_resource(ttl="2h")
def configure_db():
    dbfilepath=(Path(__file__).parent/"student.db").absolute()
    creator=lambda:sqlite3.connect(f"file:{dbfilepath}?mode=ro",uri=True)
    return SQLDatabase(create_engine("sqlite:///",creator=creator))
db=configure_db()

##toolkit
toolkit=SQLDatabaseToolkit(db=db,llm=llm)

agent=create_sql_agent(llm=llm,
                       toolkit=toolkit,
                       verbose=True,
                       agent_type=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
                       handle_parsing_errors=True,
                       max_iterations=15,
                       early_stopping_method="generate")

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "How can I help you?"}]

for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

user_query=st.chat_input(placeholder="Ask anything from the database")

if user_query:
    st.session_state.messages.append({"role":"user","content":user_query})
    st.chat_message("user").write(user_query)

    with st.chat_message("assistant"):
        streamlit_callback=StreamlitCallbackHandler(st.container())
        response=agent.invoke({"input":user_query},config={"callbacks":[streamlit_callback]})
        response=response.get("output","No response generated")
        st.session_state.messages.append({"role":"assistant","content":response})
        st.write(response)