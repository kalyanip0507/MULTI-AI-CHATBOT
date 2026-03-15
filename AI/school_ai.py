from flask import Flask, render_template, request
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from datetime import datetime
import gspread
from google.oauth2.service_account import Credentials
import webbrowser

app = Flask(__name__)

# ==============================
# GROQ SETUP
# ==============================

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    api_key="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"
)

# ==============================
# GOOGLE SHEETS SETUP
# ==============================

scope = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

creds = Credentials.from_service_account_file("credentials.json", scopes=scope)
client = gspread.authorize(creds)

sheet = client.open_by_url(
    "https://docs.google.com/spreadsheets/d/1a60e_Mb30cpsk4ZjI9vlBrnAWolE7vwTkLmGaAj_fB0/edit?gid=0#gid=0"
).sheet1


# ==============================
# AI AGENTS
# ==============================

def math_agent(question):
    messages = [
        SystemMessage(content="You are a mathematics expert. Solve math problems step by step."),
        HumanMessage(content=question)
    ]
    return llm.invoke(messages).content


def programming_agent(question):
    messages = [
        SystemMessage(content="You are a programming expert. Help students with coding and give correct code."),
        HumanMessage(content=question)
    ]
    return llm.invoke(messages).content


def english_agent(question):
    messages = [
        SystemMessage(content="You are an English teacher. Correct grammar and improve sentences."),
        HumanMessage(content=question)
    ]
    return llm.invoke(messages).content


def career_agent(question):
    messages = [
        SystemMessage(content="You are a career advisor. Guide students about jobs, skills, and career paths."),
        HumanMessage(content=question)
    ]
    return llm.invoke(messages).content


def motivation_agent(question):
    messages = [
        SystemMessage(content="You are a motivational coach. Give study tips and motivate students."),
        HumanMessage(content=question)
    ]
    return llm.invoke(messages).content


# ==============================
# FLASK ROUTE
# ==============================

@app.route("/", methods=["GET", "POST"])
def home():

    answer = ""

    if request.method == "POST":

        question = request.form["question"]
        agent = request.form["agent"]

        if agent == "math":
            answer = math_agent(question)

        elif agent == "programming":
            answer = programming_agent(question)

        elif agent == "english":
            answer = english_agent(question)

        elif agent == "career":
            answer = career_agent(question)

        elif agent == "motivation":
            answer = motivation_agent(question)

        else:
            answer = "Please select an agent."

        # Save to Google Sheets
        sheet.append_row([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            agent,
            question,
            answer
        ])

    return render_template("index.html", answer=answer)


# ==============================
# RUN APP
# ==============================

if __name__ == "__main__":
    webbrowser.open("http://127.0.0.1:5000")
    app.run(debug=True)