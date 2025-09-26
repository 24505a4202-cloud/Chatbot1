import streamlit as st
import random
import re
from datetime import datetime

class ExamChatbot:
    def __init__(self):
        self.exam_papers = {
            "computer_science": {
                "subjects": {
                    "python": ["2023", "2022", "2021", "2020"],
                    "java": ["2023", "2022", "2021"],
                    "data_structures": ["2023", "2022"],
                    "algorithms": ["2023", "2022", "2021"],
                    "database": ["2023", "2022", "2021", "2020"]
                }
            },
            "mathematics": {
                "subjects": {
                    "calculus": ["2023", "2022", "2021"],
                    "algebra": ["2023", "2022", "2021", "2020"],
                    "statistics": ["2023", "2022"]
                }
            },
            "physics": {
                "subjects": {
                    "mechanics": ["2023", "2022", "2021"],
                    "electromagnetism": ["2023", "2022"],
                    "quantum_physics": ["2023"]
                }
            }
        }
        
        self.greetings = [
            "hello", "hi", "hey", "good morning", "good afternoon", "good evening"
        ]
        
        self.farewells = [
            "bye", "goodbye", "see you", "take care", "exit", "quit"
        ]
        
        self.general_responses = {
            "how_are_you": [
                "I'm doing great! Ready to help you with exam papers.",
                "I'm functioning well! How can I assist you today?",
                "All systems go! What exam papers are you looking for?"
            ],
            "thanks": [
                "You're welcome!",
                "Happy to help!",
                "Anytime! Let me know if you need more exam papers.",
                "Glad I could assist!"
            ],
            "what_can_you_do": [
                "I can help you find previous exam papers for various subjects and years!",
                "I specialize in providing access to previous exam papers. Just ask me about specific subjects!",
                "My main purpose is to help students find exam papers from previous years."
            ]
        }

    def get_response(self, user_input):
        user_input = user_input.lower().strip()
        
        if any(greeting in user_input for greeting in self.greetings):
            return random.choice([
                "Hello! Welcome to the Exam Papers Bot! How can I help you today?",
                "Hi there! Ready to explore some previous exam papers?",
                "Hey! I'm here to help you find exam papers. What subject are you interested in?"
            ])
        
        if any(farewell in user_input for farewell in self.farewells):
            return random.choice([
                "Goodbye! Come back if you need more exam papers!",
                "See you later! Good luck with your studies!",
                "Take care! Don't hesitate to return for more academic resources!"
            ])
        
        if "how are you" in user_input:
            return random.choice(self.general_responses["how_are_you"])
        
        if any(word in user_input for word in ["thank", "thanks", "appreciate"]):
            return random.choice(self.general_responses["thanks"])
        
        if "what can you do" in user_input or "help" in user_input:
            return random.choice(self.general_responses["what_can_you_do"])
        
        return self.handle_exam_query(user_input)

    def handle_exam_query(self, user_input):
        user_input = user_input.lower()
        
        department_pattern = r'\b(computer science|mathematics|physics|cs|math|phy)\b'
        subject_pattern = r'\b(python|java|data structures|algorithms|database|calculus|algebra|statistics|mechanics|electromagnetism|quantum physics)\b'
        year_pattern = r'\b(202[0-3]|2024)\b'
        
        department_match = re.search(department_pattern, user_input)
        subject_match = re.search(subject_pattern, user_input)
        year_match = re.search(year_pattern, user_input)
        
        department = None
        subject = None
        year = None
        
        if department_match:
            dept_str = department_match.group()
            if dept_str in ["computer science", "cs"]:
                department = "computer_science"
            elif dept_str in ["mathematics", "math"]:
                department = "mathematics"
            elif dept_str in ["physics", "phy"]:
                department = "physics"
        
        if subject_match:
            subject = subject_match.group().replace(" ", "_")
        
        if year_match:
            year = year_match.group()
        
        if department and subject:
            if department in self.exam_papers:
                if subject in self.exam_papers[department]["subjects"]:
                    available_years = self.exam_papers[department]["subjects"][subject]
                    
                    if year:
                        if year in available_years:
                            return f"✅ Yes! I have the {year} exam paper for {subject.replace('_', ' ').title()} in {department.replace('_', ' ').title()}. Would you like me to provide the download link?"
                        else:
                            return f"❌ Sorry, I don't have the {year} exam paper for {subject.replace('_', ' ').title()}. Available years: {', '.join(available_years)}"
                    else:
                        return f"📚 Available exam papers for {subject.replace('_', ' ').title()} in {department.replace('_', ' ').title()}: {', '.join(available_years)}. Which year are you interested in?"
                else:
                    available_subjects = list(self.exam_papers[department]["subjects"].keys())
                    return f"❌ Subject not found. Available subjects in {department.replace('_', ' ').title()}: {', '.join([s.replace('_', ' ').title() for s in available_subjects])}"
        
        elif department:
            available_subjects = list(self.exam_papers[department]["subjects"].keys())
            return f"📖 Available subjects in {department.replace('_', ' ').title()}: {', '.join([s.replace('_', ' ').title() for s in available_subjects])}. Which subject are you interested in?"
        
        elif subject:
            departments_with_subject = []
            for dept, data in self.exam_papers.items():
                if subject in data["subjects"]:
                    departments_with_subject.append(dept.replace('_', ' ').title())
            
            if departments_with_subject:
                return f"🔍 The subject '{subject.replace('_', ' ').title()}' is available in: {', '.join(departments_with_subject)}. Which department are you from?"
            else:
                return f"❌ Sorry, I don't have exam papers for {subject.replace('_', ' ').title()} yet."
        
        if any(word in user_input for word in ["exam", "paper", "previous", "question", "subject"]):
            return "📋 I can help you find previous exam papers! Please specify:\n- Your department (Computer Science, Mathematics, Physics)\n- Subject\n- Year (optional)\n\nFor example: 'I need Python exam papers from Computer Science department'"
        
        return "🤖 I'm primarily designed to help with exam papers, but I can chat too! Try asking about:\n- Available departments/subjects\n- Specific exam papers\n- Or just say hello! 😊"

def add_message(role, content):
    st.session_state.messages.append({
        "role": role,
        "content": content,
        "timestamp": datetime.now().strftime("%H:%M:%S")
    })

def handle_user_input(user_input):
    if user_input and user_input.strip():
        add_message("user", user_input)
        bot_response = st.session_state.chatbot.get_response(user_input)
        add_message("bot", bot_response)
        st.session_state.last_processed_input = user_input

def main():
    st.set_page_config(
        page_title="Exam Papers Chatbot",
        page_icon="📚",
        layout="wide"
    )
    
    # Custom CSS to match the Grok interface
    st.markdown("""
<style>
/* General App Background */
.stApp {
    background: linear-gradient(135deg, #141e30, #243b55);
    color: #f5f5f5;
    font-family: 'Segoe UI', sans-serif;
}

/* Sidebar Styling */
.sidebar .sidebar-content {
    background: #1c1c1c;
    padding: 20px;
    border-right: 2px solid #2d2d2d;
}

/* User + Bot Messages */
.user-message {
    background: #007bff;
    color: white;
    padding: 12px 16px;
    border-radius: 15px 15px 0 15px;
    margin: 10px 0;
    max-width: 70%;
    margin-left: auto;
    box-shadow: 0px 4px 8px rgba(0,0,0,0.2);
}

.bot-message {
    background: #2d2f34;
    color: #eaeaea;
    padding: 12px 16px;
    border-radius: 15px 15px 15px 0;
    margin: 10px 0;
    max-width: 70%;
    margin-right: auto;
    box-shadow: 0px 4px 8px rgba(0,0,0,0.3);
}

/* Timestamp */
.timestamp {
    font-size: 0.75em;
    color: #aaa;
    margin-top: 5px;
    display: inline-block;
}

/* Input Box */
.stTextInput input {
    background-color: #222;
    color: #fff;
    border: 1px solid #444;
    border-radius: 10px;
    padding: 8px 12px;
    width: 100%;
}

/* Buttons */
.stButton>button {
    background: linear-gradient(135deg, #007bff, #0056b3);
    color: white;
    border: none;
    padding: 8px 16px;
    border-radius: 8px;
    font-weight: 500;
    transition: 0.3s;
}
.stButton>button:hover {
    background: linear-gradient(135deg, #0056b3, #003d80);
    transform: scale(1.05);
}

/* Info Cards (Subjects) */
.stAlert {
    background: #1f2a40;
    color: #fff;
    border-left: 4px solid #007bff;
    border-radius: 10px;
    padding: 12px;
    box-shadow: 0 4px 8px rgba(0,0,0,0.2);
}

/* Example Query Buttons */
div.stButton > button {
    margin-top: 8px;
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

    
    if 'chatbot' not in st.session_state:
        st.session_state.chatbot = ExamChatbot()
    
    if 'messages' not in st.session_state:
        st.session_state.messages = []
    
    if 'user_info' not in st.session_state:
        st.session_state.user_info = {}
    
    if 'last_processed_input' not in st.session_state:
        st.session_state.last_processed_input = ""
    
    if 'input_key' not in st.session_state:
        st.session_state.input_key = 0
    
    # Header with logo-like text
    st.markdown("<h1 style='text-align: center; color: #fff;'>📚 Exam Papers Bot</h1>", unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.markdown("<h3 style='color: #fff;'>User Profile</h3>", unsafe_allow_html=True)
        name = st.text_input("Your Name", value=st.session_state.user_info.get('name', ''))
        department = st.selectbox(
            "Your Department",
            ["", "Computer Science", "Mathematics", "Physics", "Other"]
        )
        if name:
            st.session_state.user_info['name'] = name
        if department:
            st.session_state.user_info['department'] = department
        
        st.markdown("<h3 style='color: #fff;'>Quick Actions</h3>", unsafe_allow_html=True)
        if st.button("Available Departments"):
            handle_user_input("What departments do you have?")
        if st.button("List All Subjects"):
            handle_user_input("Show me all subjects")
        if st.button("Clear Chat"):
            st.session_state.messages = []
            st.session_state.input_key += 1
    
    # Display department information
    col1, col2, col3 = st.columns(3)
    with col1:
        st.info("**Computer Science**\n- Python\n- Java\n- Data Structures\n- Algorithms\n- Database")
    with col2:
        st.info("**Mathematics**\n- Calculus\n- Algebra\n- Statistics")
    with col3:
        st.info("**Physics**\n- Mechanics\n- Electromagnetism\n- Quantum Physics")
    
    # Chat container
    st.markdown("<h3 style='color: #fff;'>💬 Chat with the Bot</h3>", unsafe_allow_html=True)
    chat_container = st.container()
    with chat_container:
        st.markdown('<div class="chat-container">', unsafe_allow_html=True)
        for message in st.session_state.messages:
            if message["role"] == "user":
                st.markdown(f"""
                <div class="user-message">
                    <strong>You</strong> <span class="timestamp">({message['timestamp']})</span><br>
                    {message['content']}
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="bot-message">
                    <strong>Bot</strong> <span class="timestamp">({message['timestamp']})</span><br>
                    {message['content'].replace('\n', '<br>')}
                </div>
                """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Input area with Send button on the right
    st.markdown("<h3 style='color: #fff;'>What do you want to know?</h3>", unsafe_allow_html=True)
    with st.form(key="chat_form"):
        col1, col2 = st.columns([4, 1])
        with col1:
            user_input = st.text_input(
                "Ask here...",
                placeholder="Type your query...",
                key=f"user_input_{st.session_state.input_key}"
            )
        with col2:
            submit_button = st.form_submit_button("Send")
        
        if submit_button:
            handle_user_input(user_input)
            st.session_state.input_key += 1
            st.rerun()
    
    # Example queries
    st.markdown("<h3 style='color: #fff;'>💡 Example Queries</h3>", unsafe_allow_html=True)
    examples_col1, examples_col2, examples_col3 = st.columns(3)
    example_queries = {
        "Get Python papers": "I need Python exam papers",
        "Available years for Calculus": "What years do you have for calculus?",
        "Computer Science subjects": "Show me Computer Science subjects",
        "Hello bot!": "Hello",
        "How are you?": "How are you?",
        "Thank you": "Thank you"
    }
    for i, (btn_text, query) in enumerate(example_queries.items()):
        col = [examples_col1, examples_col2, examples_col3][i % 3]
        with col:
            if st.button(btn_text, use_container_width=True, key=f"example_{i}"):
                handle_user_input(query)
                st.rerun()

if __name__ == "__main__":
    main()