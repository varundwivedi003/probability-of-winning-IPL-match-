import streamlit as st
import pickle
import pandas as pd

# Load the trained model
pipe = pickle.load(open('pipe.pkl', 'rb'))

# Team and city selection
teams = sorted([
    'Sunrisers Hyderabad', 'Mumbai Indians', 'Royal Challengers Bangalore',
    'Kolkata Knight Riders', 'Kings XI Punjab', 'Chennai Super Kings',
    'Rajasthan Royals', 'Delhi Capitals'
])

st.title('🏏 IPL Match Winner Prediction')

col1, col2 = st.columns(2)
with col1:
    batting_team = st.selectbox('🏏 Select the Batting Team', teams)
with col2:
    bowling_team = st.selectbox('🎯 Select the Bowling Team', teams)

cities = ['Hyderabad', 'Bangalore', 'Mumbai', 'Indore', 'Kolkata', 'Delhi',
          'Chandigarh', 'Jaipur', 'Chennai', 'Cape Town', 'Port Elizabeth',
          'Durban', 'Centurion', 'East London', 'Johannesburg', 'Kimberley',
          'Bloemfontein', 'Ahmedabad', 'Cuttack', 'Nagpur', 'Dharamsala',
          'Visakhapatnam', 'Pune', 'Raipur', 'Ranchi', 'Abu Dhabi',
          'Sharjah', 'Mohali', 'Bengaluru']
selected_city = st.selectbox('🌍 Select the City', sorted(cities))

# Toss winner only
toss_winner = st.selectbox('🏆 Toss Winner', teams)

target = st.number_input('🎯 Target Score', min_value=1)

col3, col4, col5 = st.columns(3)
with col3:
    score = st.number_input('📊 Current Score', min_value=0, max_value=target)
with col4:
    wickets_fallen = st.number_input('❌ Wickets Lost', min_value=0, max_value=9)
with col5:
    overs_completed = st.number_input('⏳ Overs Completed', min_value=0, max_value=20)

# Predict Button
if st.button('🔮 Predict Probability'):
    runs_left = target - score
    balls_left = 120 - (overs_completed * 6)
    wickets = 10 - wickets_fallen
    crr = (score / overs_completed) if overs_completed > 0 else 0
    rrr = (runs_left * 6 / balls_left) if balls_left > 0 else 0

    batting_team_won_toss = int(batting_team == toss_winner)

    # Creating DataFrame for Model
    df = pd.DataFrame({
        'batting_team': [batting_team],
        'bowling_team': [bowling_team],
        'city': [selected_city],
        'runs_left': [runs_left],
        'balls_left': [balls_left],
        'wickets': [wickets],
        'total_runs_x': [target],
        'crr': [crr],
        'rrr': [rrr],
        'batting_team_won_toss': [batting_team_won_toss]
    })

    # Prediction
    result = pipe.predict_proba(df)
    losing_prob = round(result[0][0] * 100, 2)
    winning_prob = round(result[0][1] * 100, 2)

    # Display Results
    st.subheader("📊 Winning Probability")
    st.success(f"🏆 {batting_team}: {winning_prob} %")
    st.error(f"🎯 {bowling_team}: {losing_prob} %")

    # Add Progress Bars
    st.progress(winning_prob / 100)
    st.progress(losing_prob / 100)
