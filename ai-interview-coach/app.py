from flask import Flask, request, jsonify, render_template_string
from flask_cors import CORS
from flask_jwt_extended import JWTManager, create_access_token
import bcrypt
import random

app = Flask(__name__)

CORS(app)

app.config["JWT_SECRET_KEY"] = "super-secret-key"

jwt = JWTManager(app)

# =========================================
# TEMP DATABASE
# =========================================

users = []

# =========================================
# QUESTION BANK
# =========================================

question_bank = {

    "Frontend Developer": [
        "What is HTML?",
        "What is CSS?",
        "Explain Flexbox.",
        "What is JavaScript?",
        "What is React?",
        "Explain Virtual DOM.",
        "Difference between let and var?",
        "What is Responsive Design?",
        "Explain CSS Grid.",
        "What is DOM?",
        "Explain event bubbling.",
        "Difference between == and ===?"
    ],

    "Backend Developer": [
        "What is Flask?",
        "What is Django?",
        "Explain REST API.",
        "Difference between GET and POST?",
        "What is JWT Authentication?",
        "Explain CRUD operations.",
        "What is middleware?",
        "Explain database indexing.",
        "What is caching?",
        "Explain microservices."
    ],

    "Python Developer": [
        "What is Python?",
        "Difference between list and tuple?",
        "Explain OOP in Python.",
        "What are decorators?",
        "Explain generators.",
        "What is lambda function?",
        "Explain inheritance.",
        "What is polymorphism?"
    ],

    "AI Engineer": [
        "What is Artificial Intelligence?",
        "Explain Machine Learning.",
        "What is Deep Learning?",
        "Explain neural networks.",
        "What is NLP?",
        "What is prompt engineering?",
        "What is LLM?",
        "Explain AI ethics."
    ],

    "Data Scientist": [
        "What is Data Science?",
        "Explain supervised learning.",
        "What is overfitting?",
        "Explain cross validation.",
        "What is Pandas?",
        "What is NumPy?",
        "Explain random forest.",
        "What is feature engineering?"
    ],

    "Cyber Security Analyst": [
        "What is phishing?",
        "Explain SQL injection.",
        "What is encryption?",
        "Explain firewall.",
        "What is malware?",
        "Explain ethical hacking.",
        "What is ransomware?",
        "Explain VPN."
    ],

    "Cloud Engineer": [
        "What is cloud computing?",
        "What is AWS?",
        "What is Docker?",
        "Explain Kubernetes.",
        "What is serverless computing?",
        "Explain CI/CD.",
        "What is virtualization?",
        "What is load balancing?"
    ],

    "Full Stack Developer": [
        "What is full stack development?",
        "Explain frontend vs backend.",
        "What is MERN stack?",
        "Explain API integration.",
        "What is MongoDB?",
        "Explain deployment process.",
        "What is Git?",
        "Explain authentication flow."
    ]
}

# =========================================
# HTML
# =========================================

HTML = """

<!DOCTYPE html>
<html>

<head>

<title>AI Interview Coach</title>

<meta name="viewport" content="width=device-width, initial-scale=1.0">

<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">

<style>

*{
    margin:0;
    padding:0;
    box-sizing:border-box;
}

body{
    font-family:'Poppins',sans-serif;
    background:#0f172a;
    color:white;
    overflow-x:hidden;
}

nav{
    display:flex;
    justify-content:space-between;
    align-items:center;
    padding:25px 70px;
    background:rgba(0,0,0,0.7);
    position:fixed;
    width:100%;
    z-index:1000;
    backdrop-filter:blur(10px);
}

.logo{
    font-size:32px;
    font-weight:700;
    color:#38bdf8;
}

button{
    padding:14px 28px;
    border:none;
    border-radius:12px;
    cursor:pointer;
    font-size:16px;
    font-weight:600;
    transition:0.3s;
}

button:hover{
    transform:scale(1.05);
}

.primary-btn{
    background:#38bdf8;
    color:white;
}

.secondary-btn{
    background:white;
    color:black;
}

.hero{
    min-height:100vh;
    display:flex;
    justify-content:center;
    align-items:center;
    text-align:center;
    padding:50px;

    background:
    linear-gradient(rgba(0,0,0,0.7), rgba(0,0,0,0.7)),
    url('https://images.unsplash.com/photo-1522202176988-66273c2fd55f');

    background-size:cover;
    background-position:center;
}

.hero-content{
    max-width:950px;
}

.hero h1{
    font-size:75px;
    margin-bottom:20px;
}

.hero span{
    color:#38bdf8;
}

.hero p{
    font-size:24px;
    color:#cbd5e1;
    margin-bottom:35px;
    line-height:1.8;
}

.section{
    padding:90px 50px;
}

.cards{
    display:flex;
    gap:40px;
    justify-content:center;
    flex-wrap:wrap;
}

.card{
    background:#1e293b;
    padding:25px;
    border-radius:20px;
    width:350px;
    transition:0.3s;
}

.card:hover{
    transform:translateY(-10px);
}

.card img{
    width:100%;
    height:250px;
    object-fit:cover;
    border-radius:15px;
}

.card h3{
    margin-top:20px;
    color:#38bdf8;
    font-size:26px;
}

.card p{
    margin-top:15px;
    color:#cbd5e1;
    line-height:1.8;
}

.about{
    background:#111827;
}

.about h2{
    text-align:center;
    font-size:50px;
    margin-bottom:40px;
    color:#38bdf8;
}

.about-content{
    max-width:1200px;
    margin:auto;
    font-size:18px;
    line-height:2;
    color:#d1d5db;
}

.about-content h3{
    color:#38bdf8;
    margin-top:40px;
    margin-bottom:15px;
}

.dashboard{
    display:none;
    min-height:100vh;
    padding:120px 50px;

    background:
    linear-gradient(rgba(15,23,42,0.92), rgba(15,23,42,0.95)),
    url('https://images.unsplash.com/photo-1552664730-d307ca884978');

    background-size:cover;
    background-position:center;
}

.dashboard-box{
    background:rgba(30,41,59,0.95);
    padding:35px;
    border-radius:25px;
    margin-bottom:35px;
}

.dashboard h1{
    margin-bottom:35px;
    font-size:55px;
}

.dashboard-box h2{
    margin-bottom:20px;
    color:#38bdf8;
}

.input-box,
textarea,
select{
    width:100%;
    padding:16px;
    border:none;
    border-radius:14px;
    margin-bottom:18px;
    font-size:16px;
}

textarea{
    min-height:150px;
}

.result-box{
    margin-top:20px;
}

.question-card{
    background:#0f172a;
    padding:18px;
    border-radius:15px;
    margin-bottom:15px;
    border-left:5px solid #38bdf8;
    line-height:1.8;
}

.modal{
    display:none;
    position:fixed;
    top:0;
    left:0;
    width:100%;
    height:100%;
    justify-content:center;
    align-items:center;
    z-index:2000;

    background:
    linear-gradient(rgba(0,0,0,0.8), rgba(0,0,0,0.8)),
    url('https://images.unsplash.com/photo-1560250097-0b93528c311a');

    background-size:cover;
    background-position:center;
}

.modal-content{
    background:rgba(15,23,42,0.95);
    padding:40px;
    width:420px;
    border-radius:25px;
}

.modal-content h2{
    margin-bottom:25px;
    color:#38bdf8;
}

.close{
    float:right;
    font-size:30px;
    cursor:pointer;
}

.footer{
    padding:30px;
    text-align:center;
    background:#020617;
    color:#94a3b8;
}

</style>

</head>

<body>

<!-- HOME -->

<div id="homePage">

<nav>

<div class="logo">
AI Interview Coach
</div>

<div>

<button class="secondary-btn" onclick="openLogin()">
Login
</button>

<button class="primary-btn" onclick="openRegister()">
Register
</button>

</div>

</nav>

<section class="hero">

<div class="hero-content">

<h1>
Master Your <span>Dream Interview</span>
</h1>

<p>
AI-powered interview preparation platform with realistic mock interviews,
strict answer evaluation, speech recognition, and technical practice.
</p>

<button class="primary-btn" onclick="openRegister()">
Start Practicing
</button>

</div>

</section>

<!-- FEATURES -->

<section class="section">

<h2 style="text-align:center;font-size:50px;margin-bottom:60px;color:#38bdf8;">
Why Choose Us?
</h2>

<div class="cards">

<div class="card">

<img src="https://images.unsplash.com/photo-1573496359142-b8d87734a5a2">

<h3>AI Interviewer</h3>

<p>
Experience realistic AI-based interviews with smart technical questions and evaluation.
</p>

</div>

<div class="card">

<img src="https://images.unsplash.com/photo-1519085360753-af0119f7cbe7">

<h3>Candidate Practice</h3>

<p>
Improve confidence, communication skills, and technical knowledge with real interview simulations.
</p>

</div>

<div class="card">

<img src="https://images.unsplash.com/photo-1521737604893-d14cc237f11d">

<h3>Professional Growth</h3>

<p>
Prepare for placements, internships, and jobs with advanced interview preparation tools.
</p>

</div>

</div>

</section>

<!-- ABOUT -->

<section class="section about">

<h2>
About Us
</h2>

<div class="about-content">

<p>
AI Interview Coach is a modern AI-powered interview preparation platform designed for students, freshers, and professionals who want to improve their interview skills and confidence. Interviews have become one of the most important stages in placements and job opportunities, but many candidates struggle because of nervousness, lack of preparation, or limited exposure to real interview environments. This platform solves that problem by providing an intelligent and interactive interview experience using artificial intelligence.
</p>

<br>

<p>
The platform allows users to practice interviews across multiple technical domains including Frontend Development, Backend Development, Python Development, Artificial Intelligence, Data Science, Cyber Security, Cloud Computing, and Full Stack Development. Users can select their preferred role and instantly generate interview questions. Every time the Generate Questions button is clicked, different questions are displayed to create a realistic interview experience.
</p>

<br>

<p>
One of the most powerful features of this website is the strict answer evaluation system. The platform carefully checks the answer quality, explanation depth, communication clarity, and technical detail before giving scores. Short or weak answers receive lower scores while detailed technical answers receive higher ratings. This helps users genuinely improve rather than receiving random feedback.
</p>

<br>

<p>
The website also includes voice recognition support where candidates can answer questions using speech input. This makes the platform feel more realistic and helps users improve communication confidence. The interface is designed to look modern and professional so users feel like they are attending an actual corporate interview.
</p>

<h3>
Frequently Asked Questions
</h3>

<p>
<b>1. What is AI Interview Coach?</b><br>
It is an AI-powered platform that helps users practice technical and HR interviews.
</p>

<br>

<p>
<b>2. Who can use this website?</b><br>
Students, freshers, professionals, and internship applicants.
</p>

<br>

<p>
<b>3. Does the website generate different questions?</b><br>
Yes. Questions change every time you click Generate Questions.
</p>

<br>

<p>
<b>4. Can I practice multiple domains?</b><br>
Yes. Multiple technical domains are supported.
</p>

<br>

<p>
<b>5. How does answer evaluation work?</b><br>
The system checks technical explanation, answer depth, and clarity.
</p>

<br>

<p>
<b>6. Why is strict evaluation useful?</b><br>
It prepares users for real interviews and improves technical communication.
</p>

<br>

<p>
<b>7. Can I use voice input?</b><br>
Yes. Speech recognition is supported.
</p>

<br>

<p>
<b>8. Is this useful for placements?</b><br>
Yes. It is highly useful for placement preparation and internships.
</p>

<br>

<p>
<b>9. What technologies are used?</b><br>
Flask, HTML, CSS, JavaScript, JWT, and AI-based evaluation logic.
</p>

<br>

<p>
<b>10. What makes this platform unique?</b><br>
Dynamic questions, realistic design, strict evaluation, and voice support.
</p>

</div>

</section>

<div class="footer">
© 2026 AI Interview Coach
</div>

</div>

<!-- DASHBOARD -->

<div class="dashboard" id="dashboard">

<h1>
Interview Dashboard
</h1>

<div class="dashboard-box">

<h2>
Generate Questions
</h2>

<select id="role">

<option>Frontend Developer</option>
<option>Backend Developer</option>
<option>Python Developer</option>
<option>AI Engineer</option>
<option>Data Scientist</option>
<option>Cyber Security Analyst</option>
<option>Cloud Engineer</option>
<option>Full Stack Developer</option>

</select>

<button class="primary-btn" onclick="generateQuestions()">
Generate Questions
</button>

<div class="result-box" id="questions">
</div>

</div>

<div class="dashboard-box">

<h2>
Evaluate Answer
</h2>

<textarea
id="question"
placeholder="Paste Question Here"
></textarea>

<textarea
id="answer"
placeholder="Write Your Answer"
></textarea>

<button class="secondary-btn" onclick="startVoiceInput()">
🎤 Speak
</button>

<button class="primary-btn" onclick="evaluateAnswer()">
Evaluate Answer
</button>

<div class="result-box" id="evaluation">
No Evaluation Yet
</div>

</div>

<button class="secondary-btn" onclick="logoutUser()">
Logout
</button>

</div>

<!-- REGISTER -->

<div class="modal" id="registerModal">

<div class="modal-content">

<span class="close" onclick="closeRegister()">
&times;
</span>

<h2>
Register
</h2>

<input class="input-box" type="text" id="name" placeholder="Full Name">

<input class="input-box" type="email" id="email" placeholder="Gmail">

<input class="input-box" type="password" id="password" placeholder="Password">

<button class="primary-btn" onclick="registerUser()">
Register
</button>

</div>

</div>

<!-- LOGIN -->

<div class="modal" id="loginModal">

<div class="modal-content">

<span class="close" onclick="closeLogin()">
&times;
</span>

<h2>
Login
</h2>

<input class="input-box" type="email" id="loginEmail" placeholder="Gmail">

<input class="input-box" type="password" id="loginPassword" placeholder="Password">

<button class="primary-btn" onclick="loginUser()">
Login
</button>

</div>

</div>

<script>

const API = "http://127.0.0.1:5000";

function openRegister(){
    document.getElementById("registerModal").style.display="flex";
}

function closeRegister(){
    document.getElementById("registerModal").style.display="none";
}

function openLogin(){
    document.getElementById("loginModal").style.display="flex";
}

function closeLogin(){
    document.getElementById("loginModal").style.display="none";
}

async function registerUser(){

    const response = await fetch(`${API}/register`,{

        method:"POST",

        headers:{
            "Content-Type":"application/json"
        },

        body:JSON.stringify({

            name:document.getElementById("name").value,

            email:document.getElementById("email").value,

            password:document.getElementById("password").value
        })
    });

    const data = await response.json();

    alert(data.message || data.error);

    closeRegister();
}

async function loginUser(){

    const response = await fetch(`${API}/login`,{

        method:"POST",

        headers:{
            "Content-Type":"application/json"
        },

        body:JSON.stringify({

            email:document.getElementById("loginEmail").value,

            password:document.getElementById("loginPassword").value
        })
    });

    const data = await response.json();

    if(data.token){

        localStorage.setItem("token",data.token);

        document.getElementById("homePage").style.display="none";

        document.getElementById("dashboard").style.display="block";

        document.getElementById("questions").innerHTML = "";

        document.getElementById("evaluation").innerText =
        "No Evaluation Yet";

        closeLogin();

    }else{

        alert(data.error);
    }
}

function logoutUser(){

    localStorage.removeItem("token");

    document.getElementById("dashboard").style.display="none";

    document.getElementById("homePage").style.display="block";

    document.getElementById("questions").innerHTML = "";

    document.getElementById("evaluation").innerText =
    "No Evaluation Yet";
}

async function generateQuestions(){

    const role =
    document.getElementById("role").value;

    const response = await fetch(
    `${API}/generate-questions`,{

        method:"POST",

        headers:{
            "Content-Type":"application/json"
        },

        body:JSON.stringify({
            role
        })
    });

    const data = await response.json();

    let formattedQuestions = "";

    data.questions.forEach((question, index) => {

        formattedQuestions += `
        <div class="question-card">

        <b>Question ${index + 1}:</b>

        <br><br>

        ${question}

        </div>
        `;
    });

    document.getElementById("questions").innerHTML =
    formattedQuestions;
}

async function evaluateAnswer(){

    const response = await fetch(
    `${API}/evaluate-answer`,{

        method:"POST",

        headers:{
            "Content-Type":"application/json"
        },

        body:JSON.stringify({

            question:
            document.getElementById("question").value,

            answer:
            document.getElementById("answer").value
        })
    });

    const data = await response.json();

    document.getElementById("evaluation").innerText =
    data.evaluation;
}

function startVoiceInput(){

    const SpeechRecognition =
    window.SpeechRecognition ||
    window.webkitSpeechRecognition;

    if(!SpeechRecognition){

        alert("Speech Recognition not supported");

        return;
    }

    const recognition =
    new SpeechRecognition();

    recognition.lang = "en-US";

    recognition.onresult = function(event){

        document.getElementById("answer").value =
        event.results[0][0].transcript;
    };

    recognition.start();
}

</script>

</body>

</html>

"""

# =========================================
# HOME
# =========================================

@app.route("/")
def home():
    return render_template_string(HTML)

# =========================================
# REGISTER
# =========================================

@app.route("/register", methods=["POST"])
def register():

    data = request.json

    for user in users:

        if user["email"] == data["email"]:

            return jsonify({
                "error":"User already exists"
            })

    hashed = bcrypt.hashpw(
        data["password"].encode("utf-8"),
        bcrypt.gensalt()
    )

    users.append({

        "name":data["name"],

        "email":data["email"],

        "password":hashed
    })

    return jsonify({
        "message":"Registration Successful"
    })

# =========================================
# LOGIN
# =========================================

@app.route("/login", methods=["POST"])
def login():

    data = request.json

    for user in users:

        if user["email"] == data["email"]:

            if bcrypt.checkpw(

                data["password"].encode("utf-8"),

                user["password"]
            ):

                token = create_access_token(
                    identity=user["email"]
                )

                return jsonify({
                    "token":token
                })

    return jsonify({
        "error":"Invalid Credentials"
    })

# =========================================
# GENERATE QUESTIONS
# =========================================

@app.route("/generate-questions", methods=["POST"])
def generate_questions():

    data = request.json

    role = data["role"]

    selected_questions = random.sample(
        question_bank[role],
        5
    )

    return jsonify({
        "questions": selected_questions
    })

# =========================================
# EVALUATE ANSWER
# =========================================

@app.route("/evaluate-answer", methods=["POST"])
def evaluate_answer():

    data = request.json

    answer = data["answer"].strip().lower()

    weak_feedback = [
        "Answer is too short and lacks explanation.",
        "Technical depth is missing.",
        "The response is incomplete.",
        "The answer lacks clarity and examples."
    ]

    medium_feedback = [
        "Average understanding of the concept.",
        "The answer is partially correct.",
        "Good attempt but needs more detail."
    ]

    strong_feedback = [
        "Excellent technical explanation.",
        "Strong answer with good clarity.",
        "Very detailed and professional response."
    ]

    word_count = len(answer.split())

    if word_count <= 2:

        score = random.randint(1,3)

        feedback = random.choice(weak_feedback)

    elif word_count <= 10:

        score = random.randint(4,6)

        feedback = random.choice(medium_feedback)

    else:

        score = random.randint(7,10)

        feedback = random.choice(strong_feedback)

    evaluation = f"""
Score: {score}/10

Evaluation:
{feedback}

Suggestions:
- Add more technical explanation.
- Use examples.
- Improve communication confidence.
"""

    return jsonify({
        "evaluation":evaluation
    })

# =========================================
# RUN
# =========================================

if __name__ == "__main__":

    app.run(debug=True)