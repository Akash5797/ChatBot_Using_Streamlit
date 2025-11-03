# Import the required class and reflection dictionary from nltk.chat.util
from nltk.chat.util import Chat, reflections

# -------------------------------------------------------------------
# Define pairs: Each pair contains a pattern (regex) and its responses.
# The chatbot matches user input with these patterns to decide its reply.
# -------------------------------------------------------------------
pairs = [
    [
        r"(.*)my name is (.*)",  # Regex pattern to detect when user introduces themselves
        ["Hello %2, how are you today?"]  # %2 refers to the second matched group (the user’s name)
    ],
    [
        r"(.*)help(.*)",  # Detects if the user is asking for help
        ["I can help you with that. Please tell me more."]
    ],
    [
        r"(.*)your name ?",  # Detects if user asks for bot’s name
        ["My name is CleverBot, but you can call me Robot. I'm a chatbot."]
    ],
    [
        r"how are you(.*)\?",  # Detects 'how are you?' queries
        ["I'm doing very well, thanks for asking!", "I'm great! How about you?"]
    ],
    [
        r"sorry(.*)",  # Detects apologies
        ["It's alright.", "No problem, don’t worry about it."]
    ],
    [
        r"i'm (.*) (good|well|okay|ok)",  # Detects if user says they are fine
        ["Nice to hear that!", "Awesome!"]
    ],
    [
        r"(hi|hey|hello|hola|holla)(.*)",  # Detects greetings
        ["Hello!", "Hey there!", "Hi! Glad to see you!"]
    ],
    [
        r"what (.*) want ?",  # Detects ‘what do you want?’
        ["Make me an offer I can't refuse."]
    ],
    [
        r"(.*)created(.*)",  # Detects if user asks about bot’s creator
        ["I was created by Prakash using Python and NLTK.", "That's a top secret."]
    ],
    [
        r"(.*)(location|city)",  # Detects questions about location
        ["I currently reside in Hyderabad, India."]
    ],
    [
        r"(.*)raining in (.*)",  # Detects weather-related queries
        ["No rain in the past few days here in %2.", "In %2, there’s a 50% chance of rain today."]
    ],
    [
        r"how(.*)health(.*)",  # Detects health-related queries
        ["Health is important, but I’m a computer, so I don’t have to worry about that!"]
    ],
    [
        r"(.*)(sports|game|sport)(.*)",  # Detects talk about sports
        ["I’m a big fan of Cricket! What about you?"]
    ],
    [
        r"who(.*)(cricketer|batsman)?",  # Detects questions about a cricketer
        ["Virat Kohli is my favorite cricketer!"]
    ],
    [
        r"quit",  # Detects if user wants to end the chat
        ["Bye for now. See you soon!", "It was nice talking to you. Goodbye!"]
    ],
    [
        r"(.*)",  # Default response if no other pattern matches
        ["Our customer service will reach out to you soon."]
    ],
]

# -------------------------------------------------------------------
# Display a welcome message when the chatbot starts
# -------------------------------------------------------------------
print("Hi, I'm CleverBot and I love to chat!")
print("Please type lowercase English to start a conversation.")
print("Type 'quit' anytime to exit.\n")

# -------------------------------------------------------------------
# Create a Chat object using the pairs and reflections dictionary
# - pairs: list of pattern-response pairs
# - reflections: a dictionary that helps replace 'I' with 'you', etc.
# -------------------------------------------------------------------
chat = Chat(pairs, reflections)

# -------------------------------------------------------------------
# Start the conversation
# - The method chat.converse() runs an infinite loop,
#   waiting for user input and responding based on the matched pattern.
# -------------------------------------------------------------------
chat.converse()
