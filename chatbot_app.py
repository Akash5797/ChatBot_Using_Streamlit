# chatbot_app.py

import streamlit as st
from nltk.chat.util import Chat, reflections

# ---------------------------
# Define Chatbot Pairs
# ---------------------------
pairs = [
    [
        r"(.*)my name is (.*)",
        ["Hello %2, how are you today?"]
    ],
    [
        r"(.*)help(.*)",
        ["I can help you with that. Please tell me more."]
    ],
    [
        r"(.*)your name ?",
        ["My name is CleverBot, but you can call me Robot. I'm a chatbot."]
    ],
    [
        r"how are you(.*)\?",
        ["I'm doing very well, thanks for asking!", "I'm great! How about you?"]
    ],
    [
        r"sorry(.*)",
        ["It's alright.", "No problem, don’t worry about it."]
    ],
    [
        r"i'm (.*) (good|well|okay|ok)",
        ["Nice to hear that!", "Awesome!"]
    ],
    [
        r"(hi|hey|hello|hola|holla)(.*)",
        ["Hello!", "Hey there!", "Hi! Glad to see you!"]
    ],
    [
        r"what (.*) want ?",
        ["Make me an offer I can't refuse."]
    ],
    [
        r"(.*)created(.*)",
        ["I was created by Prakash using Python and NLTK.", "That's a top secret."]
    ],
    [
        r"(.*)(location|city)",
        ["I currently reside in Hyderabad, India."]
    ],
    [
        r"(.*)raining in (.*)",
        ["No rain in the past few days here in %2.", "In %2, there’s a 50% chance of rain today."]
    ],
    [
        r"how(.*)health(.*)",
        ["Health is important, but I’m a computer, so I don’t have to worry about that!"]
    ],
    [
        r"(.*)(sports|game|sport)(.*)",
        ["I’m a big fan of Cricket! What about you?"]
    ],
    [
        r"who(.*)(cricketer|batsman)?",
        ["Virat Kohli is my favorite cricketer!"]
    ],
    [
        r"quit",
        ["Bye for now. See you soon!", "It was nice talking to you. Goodbye!"]
    ],
    [
        r"(.*)",
        ["Our customer service will reach out to you soon."]
    ],
]

# ---------------------------
# Initialize the Chatbot
# ---------------------------
chatbot = Chat(pairs, reflections)

# ---------------------------
# Streamlit UI Design
# ---------------------------
st.set_page_config(page_title="ChatBot Chat", layout="centered")

st.title("Your Friendly Chatbot Created By Akash")
st.markdown("Talk to ChatBot below! Type your messages and see how it responds.")

# ---------------------------
# Session State to Store Chat History
# ---------------------------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ---------------------------
# Chat Input Box
# ---------------------------
user_input = st.text_input("You:", placeholder="Type your message here...")

# ---------------------------
# Handle User Input and Bot Response
# ---------------------------
if user_input:
    if user_input.lower() == "quit":
        st.session_state.chat_history.append(("You", user_input))
        st.session_state.chat_history.append(("CleverBot", "Goodbye!"))
    else:
        response = chatbot.respond(user_input)
        st.session_state.chat_history.append(("You", user_input))
        st.session_state.chat_history.append(("CleverBot", response))

# ---------------------------
# Display Chat History
# ---------------------------
st.markdown("### Conversation")
for sender, message in st.session_state.chat_history:
    if sender == "You":
        st.markdown(f"**{sender}:** {message}")
    else:
        st.markdown(f"**{sender}:** {message}")

# ---------------------------
# Add a "Clear Chat" Button
# ---------------------------
if st.button("Clear Chat"):
    st.session_state.chat_history = []
    st.experimental_rerun()

# ---------------------------
# Footer
# ---------------------------
st.markdown("---")
st.markdown("Made with using **Streamlit** and **NLTK**")
