import streamlit as st
from google import generativeai as genai

# Configure Gemini
GEMINI_API_KEY = 'AIzaSyCgCeFFiGRz7RUKg9fh2v0A_AVsd2PObRA'
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('models/gemini-1.5-flash')

st.markdown("""
    <!-- Import Google Font (Montserrat) -->
    <link href="https://fonts.googleapis.com/css2?family=Montserrat&display=swap" rel="stylesheet">

    <!-- Import Font Awesome -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">

    <!-- Custom Title with Icon -->
    <h2 style='
        font-size: 48px;
        color: #FFFFFF;
        text-align: center;
        margin-top: 30px;
        font-weight: 700;
    '>
        <i class="fas fa-dumbbell" style="color:#2E8B57; margin-right:10px;"></i>
        The Healthy Hustle
            <i class="fas fa-dumbbell" style="color:#2E8B57; margin-right:10px;"></i>
    </h2>
""", unsafe_allow_html=True)



age = st.number_input('enter your age')
age = int(age)

st.divider()

gender = st.radio("Gender", ["Male", "Female"])

st.divider()

st.subheader("Enter Your Height")

unit = st.radio("Select unit:", ["Centimeters", "Feet/Inches"])

if unit == "Centimeters":
    height_cm = st.number_input("Height (cm)", min_value=0.0, step=0.1)
else:
    feet = st.number_input("Feet", min_value=0, step=1)
    inches = st.number_input("Inches", min_value=0.0, max_value=11.9, step=0.1)
    height_cm = round((feet * 30.48) + (inches * 2.54), 2)

st.divider()

st.subheader("Enter Your Weight")

unit = st.radio("Select unit:", ["Kilograms (kg)", "Pounds (lbs)"])

if unit == "Kilograms (kg)":
    weight_kg = st.number_input("Weight (kg)", min_value=0.0, step=0.1)
else:
    weight_lbs = st.number_input("Weight (lbs)", min_value=0.0, step=0.1)
    weight_kg = round(weight_lbs * 0.453592, 2)

st.write(f'your bmi is {(weight_kg)/(int(height_cm/100) ^ 2)}')

st.divider()


goal = st.radio(
    "What is your primary fitness goal?",
    ["Fat Loss", "Muscle Gain", "Tone Up", "Increase Stamina", "General Fitness", "Other"]
)

st.divider()

activity_level = st.selectbox(
    "How active are you daily?",
    [
        "Sedentary (little or no exercise)",
        "Lightly active (light exercise/sports 1–3 days/week)",
        "Moderately active (moderate exercise/sports 3–5 days/week)",
        "Very active (hard exercise/sports 6–7 days a week)"
    ]
)

st.divider()

st.subheader("Current Exercise Routine")

exercise = st.radio(
    "Do you currently exercise?",
    ["Yes", "No"]
)

if exercise == "Yes":
    do_you_exersize = st.time_input('please tell us about your exersize')
else:
    do_you_exersize = 'no exersize'

st.divider()

gym_access = st.radio(
    "Do you have access to a gym?",
    ["Yes", "No"]
)

st.divider()

exercise_time = st.selectbox(
    "How much time can you give to exercise each day?",
    ["15 minutes", "30 minutes", "45 minutes", "1 hour", "More than 1 hour"]
)

st.divider()

medial_condition = st.text_input('please enter your medical condition if any')

st.divider()

any_medications = st.text_input('please tell me if you take any medications')

st.divider()

diet_preferance_or_restrictions = st.text_input('Any dietary restrictions or preferences')

st.divider()

meals_per_day = st.text_input('How many meals do you typically eat per day')

st.divider()

Foods_you_dislike_want_to_avoid = st.text_input('Foods you dislike or want to avoid?')

st.divider()

eat_at_home_or_outside = st.text_input('Do you cook at home or mostly eat out')

st.divider()

name = st.text_input('please enter your name')

st.title('"Be the Best Version of You"')

prompt = f'''
you are a workout and diet plan generator gi=enerating workout plan based on parents details in a school exhibisionthe details are
age {age}
gender {gender}
height {height_cm}
weight {weight_kg}
goal {goal}
activity_leavel {activity_level}
do you exersize {exercise} if yes about it {do_you_exersize}
gym acces {gym_access}
exersize time {exercise_time}
medical condition {medial_condition}
medications {any_medications}
dietary restrictions {diet_preferance_or_restrictions}
meals per day {meals_per_day}
foods you dislike {Foods_you_dislike_want_to_avoid}
do you cook at home {eat_at_home_or_outside}
name {name}

generate the full week exersize plan with rest in between and a full week diet plan according to indian household

'''

if st.button('generate the plan'):
    response = model.generate_content(prompt)
    st.write(response.text)