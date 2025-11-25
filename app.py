import streamlit as st

def main():
    st.title("ArXiv Domain Expert Chatbot")
    st.write("Welcome to the ArXiv chatbot trained on Computer Science papers.")
    st.write("Use the sidebar to search for papers, ask questions, and get explanations.")

    # Sidebar menu
    menu = ["Home", "Paper Search", "Chatbot"]
    choice = st.sidebar.selectbox("Menu", menu)

    if choice == "Home":
        st.subheader("Home")
        st.write("This chatbot can answer complex queries and explain concepts from Computer Science research papers.")
    elif choice == "Paper Search":
        st.subheader("Paper Search")
        st.write("Search for research papers here. (Feature to be implemented)")
    elif choice == "Chatbot":
        st.subheader("Chatbot")
        st.write("Ask complex questions and get explanations here. (Feature to be implemented)")

if __name__ == "__main__":
    main()
