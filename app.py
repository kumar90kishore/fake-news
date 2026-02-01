"""
Simple Web Interface for Fake News Detection
Run with: streamlit run app.py
"""
try:
    import streamlit as st
    import pandas as pd
    from predict import FakeNewsPredictor
    import matplotlib.pyplot as plt
    
    # Page configuration
    st.set_page_config(
        page_title="Fake News Detector",
        page_icon="📰",
        layout="wide"
    )
    
    # Title
    st.title("📰 Fake News Detection System")
    st.write("Detect whether a news article is Real or Fake using Machine Learning")
    
    # Sidebar
    st.sidebar.header("About")
    st.sidebar.info(
        "This application uses Machine Learning to detect fake news articles. "
        "Enter a news article text and get instant predictions with confidence scores."
    )
    
    st.sidebar.header("Model Information")
    st.sidebar.write("- **Algorithm:** Logistic Regression")
    st.sidebar.write("- **Training Data:** 102,134 articles")
    st.sidebar.write("- **Accuracy:** 97.6%")
    st.sidebar.write("- **Features:** 10,000 TF-IDF features")
    st.sidebar.write("- **Real News:** 50,028 articles")
    st.sidebar.write("- **Fake News:** 52,106 articles")
    
    # Main interface
    st.header("Enter News Article")
    
    # Text input
    user_input = st.text_area(
        "Paste the news article text here:",
        height=200,
        placeholder="Enter or paste the news article text here..."
    )
    
    # Predict button
    if st.button("Analyze Article", type="primary"):
        if user_input.strip():
            with st.spinner("Analyzing..."):
                try:
                    # Load predictor
                    predictor = FakeNewsPredictor()
                    
                    # Make prediction
                    result = predictor.predict(user_input)
                    
                    # Display results
                    st.header("Analysis Results")
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        # Prediction result
                        if result['prediction'] == 'Real News':
                            st.success(f"✅ {result['prediction']}")
                        else:
                            st.error(f"❌ {result['prediction']}")
                        
                        st.metric("Confidence", f"{result['confidence']:.2f}%")
                    
                    with col2:
                        # Probability chart
                        fig, ax = plt.subplots(figsize=(6, 4))
                        categories = ['Fake', 'Real']
                        probabilities = [result['fake_probability'], result['real_probability']]
                        colors = ['#ff6b6b', '#51cf66']
                        
                        ax.bar(categories, probabilities, color=colors)
                        ax.set_ylabel('Probability (%)')
                        ax.set_title('Prediction Probabilities')
                        ax.set_ylim([0, 100])
                        
                        for i, v in enumerate(probabilities):
                            ax.text(i, v + 2, f'{v:.2f}%', ha='center', fontweight='bold')
                        
                        st.pyplot(fig)
                    
                    # Detailed results
                    st.subheader("Detailed Analysis")
                    col3, col4 = st.columns(2)
                    
                    with col3:
                        st.metric("Fake News Probability", f"{result['fake_probability']:.2f}%")
                    
                    with col4:
                        st.metric("Real News Probability", f"{result['real_probability']:.2f}%")
                    
                except Exception as e:
                    st.error(f"Error: {str(e)}")
                    st.info("Please make sure the model is trained first by running train_model.py")
        else:
            st.warning("Please enter some text to analyze!")
    
    # Example articles
    st.header("Try Example Articles")
    
    examples = {
        "Real News Example": "Reuters - The Federal Reserve announced interest rate policy changes following economic review. Officials stated the decision was based on current inflation data and employment figures from the Bureau of Labor Statistics.",
        "Fake News Example": "BREAKING: Doctors HATE This Woman! She Discovered ONE WEIRD TRICK That Cures All Diseases! Big Pharma Doesn't Want You To Know! Click Now Before It's Deleted Forever!"
    }
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("Load Real News Example"):
            st.session_state.example_text = examples["Real News Example"]
            st.rerun()
    
    with col2:
        if st.button("Load Fake News Example"):
            st.session_state.example_text = examples["Fake News Example"]
            st.rerun()
    
    if 'example_text' in st.session_state:
        st.info(f"Example loaded: {st.session_state.example_text}")
    
    # Footer
    st.markdown("---")
    st.markdown(
        "<div style='text-align: center'>Made for MCA AI Project - Fake News Detection</div>",
        unsafe_allow_html=True
    )

except ImportError:
    print("Streamlit not installed. Install with: pip install streamlit")
    print("Then run: streamlit run app.py")
