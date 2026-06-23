import streamlit as st

st.set_page_config(page_title="Cruise Career Navigator", page_icon="🚢")

st.title("🚢 Cruise Career Navigator")
st.write("Discover cruise industry careers based on your interests, major, and goals.")

name = st.text_input("What is your name?")

major = st.selectbox(
    "What are you studying or interested in?",
    [
        "Business",
        "Finance",
        "Marketing",
        "Hospitality",
        "Technology / AI",
        "International Business",
        "Environmental Sustainability",
        "Law / Policy",
        "Not sure yet"
    ]
)

interest = st.selectbox(
    "What sounds most interesting to you?",
    [
        "Making business decisions",
        "Working with numbers and money",
        "Helping customers have great experiences",
        "Using AI or technology",
        "Traveling and learning about other countries",
        "Solving environmental problems",
        "Planning events or trips",
        "Managing people"
    ]
)

travel = st.radio(
    "Would you like a career that involves travel?",
    ["Yes", "Maybe", "No"]
)

work_style = st.selectbox(
    "What kind of work style do you prefer?",
    [
        "Working with people",
        "Working with data",
        "Creative work",
        "Leadership and management",
        "Problem solving",
        "Research and strategy"
    ]
)

if st.button("Find My Cruise Career"):
    st.subheader(f"Career Matches for {name if name else 'You'}")

    careers = []

    if major in ["Finance", "Business", "International Business"] or interest == "Working with numbers and money":
        careers.append({
            "title": "Revenue Management Analyst",
            "description": "Helps cruise companies decide ticket prices based on demand, season, ship capacity, and destinations.",
            "skills": "Excel, data analysis, finance, pricing strategy",
            "why": "Great for students interested in business, finance, and decision-making."
        })

    if major in ["Marketing", "Business"] or interest == "Planning events or trips":
        careers.append({
            "title": "Cruise Marketing Coordinator",
            "description": "Promotes cruise packages, destinations, loyalty programs, and brand campaigns.",
            "skills": "Communication, social media, branding, creativity",
            "why": "Great for students who enjoy creativity and business."
        })

    if major in ["Hospitality", "International Business"] or interest == "Helping customers have great experiences":
        careers.append({
            "title": "Guest Experience Manager",
            "description": "Improves the passenger experience before, during, and after a cruise.",
            "skills": "Customer service, leadership, hospitality, problem-solving",
            "why": "Great for students who enjoy working with people."
        })

    if major == "Technology / AI" or interest == "Using AI or technology":
        careers.append({
            "title": "AI Operations Analyst",
            "description": "Uses AI and data to improve cruise operations, scheduling, customer service, and ship efficiency.",
            "skills": "AI tools, data analysis, Python, problem-solving",
            "why": "Great for students interested in technology and innovation."
        })

    if major == "Environmental Sustainability" or interest == "Solving environmental problems":
        careers.append({
            "title": "Cruise Sustainability Analyst",
            "description": "Works on reducing waste, emissions, fuel usage, and environmental impact in the cruise industry.",
            "skills": "Research, sustainability, environmental policy, data analysis",
            "why": "Great for students who care about the environment."
        })

    if major == "Law / Policy":
        careers.append({
            "title": "Maritime Compliance Specialist",
            "description": "Helps cruise companies follow international laws, safety rules, labor policies, and port regulations.",
            "skills": "Research, law, policy, international regulations",
            "why": "Great for students interested in law and global business."
        })

    if not careers:
        careers.append({
            "title": "Cruise Business Strategy Intern",
            "description": "Researches trends in the cruise industry and helps companies make better business decisions.",
            "skills": "Research, communication, business analysis, presentations",
            "why": "Great for students still exploring their interests."
        })

    for career in careers:
        st.markdown(f"### {career['title']}")
        st.write(career["description"])
        st.write(f"**Skills to build:** {career['skills']}")
        st.write(f"**Why this fits:** {career['why']}")
        st.divider()

    st.subheader("Companies to Research")
    st.write("- Royal Caribbean Group")
    st.write("- Carnival Corporation")
    st.write("- Norwegian Cruise Line Holdings")
    st.write("- MSC Cruises")
    st.write("- Virgin Voyages")

    st.subheader("Networking Message Template")
    st.write(
        "Hi, my name is "
        + (name if name else "[Your Name]")
        + ". I am interested in learning more about careers in the cruise industry, especially in areas like business, international operations, and innovation. I would really appreciate the opportunity to ask you a few questions about your career path and advice for students."
    )

    st.subheader("Next Steps")
    st.write("1. Research one cruise company.")
    st.write("2. Find one professional on LinkedIn.")
    st.write("3. Send a short networking message.")
    st.write("4. Learn one skill related to your matched career.")
