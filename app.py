import streamlit as st
import os
from openai import OpenAI

# Initialize OpenAI client
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY", "your-api-key-here")
client = OpenAI(api_key=OPENAI_API_KEY)

# the newest OpenAI model is "gpt-4o" which was released May 13, 2024.
# do not change this unless explicitly requested by the user
MODEL = "gpt-4o"

def initialize_session_state():
    """Initialize session state variables for the chat application"""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "api_error" not in st.session_state:
        st.session_state.api_error = None

def get_ai_response(messages):
    """Get response from OpenAI API"""
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            temperature=0.7,
            max_tokens=1000
        )
        return response.choices[0].message.content, None
    except Exception as e:
        error_msg = f"OpenAI API Error: {str(e)}"
        if "authentication" in str(e).lower():
            error_msg = "Authentication failed. Please check your OpenAI API key."
        elif "rate limit" in str(e).lower():
            error_msg = "Rate limit exceeded. Please try again later."
        elif "quota" in str(e).lower():
            error_msg = "API quota exceeded. Please check your OpenAI account."
        return None, error_msg

def display_chat_messages():
    """Display all messages in the chat history"""
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

def main():
    """Main application function"""
    # Initialize session state
    initialize_session_state()
    
    # Page configuration
    st.set_page_config(
        page_title="AI Chatbot",
        page_icon="🤖",
        layout="centered"
    )
    
    # App header
    st.title("🤖 AI Chatbot")
    st.caption("Powered by OpenAI GPT-4o")
    
    # Display API key status
    if OPENAI_API_KEY == "your-api-key-here":
        st.warning("⚠️ Please set your OpenAI API key in the environment variable 'OPENAI_API_KEY'")
        st.info("You can get your API key from: https://platform.openai.com/api-keys")
        return
    
    # Display any API errors
    if st.session_state.api_error:
        st.error(st.session_state.api_error)
        st.session_state.api_error = None
    
    # Chat interface
    st.subheader("Chat")
    
    # Display chat history
    display_chat_messages()
    
    # Chat input
    if user_input := st.chat_input("Type your message here..."):
        # Validate input
        if not user_input.strip():
            st.error("Please enter a valid message.")
            return
        
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": user_input})
        
        # Display user message immediately
        with st.chat_message("user"):
            st.write(user_input)
        
        # Generate AI response
        with st.chat_message("assistant"):
            # Show loading spinner
            with st.spinner("Thinking..."):
                # Prepare messages for API call
                api_messages = [
                    {"role": "system", "content": "You are a helpful AI assistant. Provide clear, concise, and helpful responses to user questions."}
                ]
                api_messages.extend(st.session_state.messages)
                
                # Get AI response
                ai_response, error = get_ai_response(api_messages)
                
                if error:
                    st.session_state.api_error = error
                    st.rerun()
                else:
                    # Display AI response
                    st.write(ai_response)
                    
                    # Add AI response to chat history
                    st.session_state.messages.append({"role": "assistant", "content": ai_response})
    
    # Sidebar with additional features
    with st.sidebar:
        st.header("Chat Options")
        
        # Clear chat button
        if st.button("🗑️ Clear Chat", type="secondary"):
            st.session_state.messages = []
            st.session_state.api_error = None
            st.rerun()
        
        # Chat statistics
        st.subheader("Chat Statistics")
        total_messages = len(st.session_state.messages)
        user_messages = len([msg for msg in st.session_state.messages if msg["role"] == "user"])
        ai_messages = len([msg for msg in st.session_state.messages if msg["role"] == "assistant"])
        
        st.metric("Total Messages", total_messages)
        st.metric("Your Messages", user_messages)
        st.metric("AI Messages", ai_messages)
        
        # Model information
        st.subheader("Model Information")
        st.info(f"**Model:** {MODEL}\n**Provider:** OpenAI")
        
        # Instructions
        st.subheader("How to Use")
        st.markdown("""
        1. Type your message in the chat input below
        2. Press Enter or click send
        3. Wait for the AI response
        4. Continue the conversation naturally
        5. Use "Clear Chat" to start fresh
        """)
        
        # API Key status
        st.subheader("API Status")
        if OPENAI_API_KEY and OPENAI_API_KEY != "your-api-key-here":
            st.success("✅ API Key configured")
        else:
            st.error("❌ API Key not set")

if __name__ == "__main__":
    main()
