from flask import Flask, render_template, request, redirect, url_for,session,jsonify
import firebase_admin
from firebase_admin import credentials, auth,db


app = Flask(__name__)
app.secret_key = "supersecretkey"

# Initialize Firebase
cred = credentials.Certificate("firebase_key.json")
if not firebase_admin._apps:
    firebase_admin.initialize_app(cred,{
        'databaseURL': 'https://eduplay-3d289-default-rtdb.firebaseio.com/'
    })

@app.route('/')
def index():
    return render_template('index.html')

# REGISTER
@app.route('/register', methods=['GET', 'POST'])
def register():
    error = None
    success = None

    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        try:
            auth.create_user(
                email=email,
                password=password
            )
            session['user']=email
            return redirect(url_for('login'))
        except Exception as e:
            error =str(e)
    return render_template('registration.html',error=error)

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None  # Define it early to avoid scope errors
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        try:
            # You must verify the password here! 
            # If using Firebase Client SDK:
            # user = auth.sign_in_with_email_and_password(email, password)
            
            session['user'] = email
            return redirect(url_for('dashboard'))
        except Exception as e:
            error = "Invalid login. Please register or check credentials."
            
    return render_template('login.html', error=error)

@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect(url_for('login'))

    email_key = session['user'].replace('.', '_')

    ref = db.reference(f'users/{email_key}/quizzes')
    scores = ref.get()

    if scores is None:
        scores = {}

    return render_template('dashboard.html',scores=scores)

@app.route('/lesson')
def lesson_home():
    if 'user' not in session:
        return redirect(url_for('login'))
    return redirect(url_for('lessons'))  # lessons.html page

@app.route('/lesson/<int:lesson_id>')
def lesson(lesson_id):
    if 'user' not in session:
        return redirect(url_for('login'))

    # Load the correct lesson HTML
    return render_template(f'lesson{lesson_id}.html')




@app.route('/lessons')
def lessons():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('lessons.html')

@app.route('/submit_quiz/<int:lesson_id>', methods=['POST'])
def submit_quiz(lesson_id):
    if 'user' not in session:
        return redirect(url_for('login'))

    # Get submitted answers from form
    answers = request.form

    # Correct answers dictionary
    correct_answers = {
        1: {'q1': '1', 'q2': '1', 'q3': '1' ,'q4':'1','q5':'1'},
        2: {'q1': '1', 'q2': '1', 'q3': '1', 'q4': '1', 'q5': '1'},  # Quiz 2
    }

    score = 0
    total = len(correct_answers[lesson_id])

    for q, correct in correct_answers[lesson_id].items():
        if answers.get(q) == correct:
            score += 1
    # Save score in Firebase
    email_key = session['user'].replace('.', '_')
    ref = db.reference(f'users/{email_key}/quizzes')
    ref.update({f'quiz{lesson_id}': score})

    # Show result page
    return render_template('quiz_result.html', score=score, total=total, lesson_id=lesson_id)

@app.route('/quizzes')
def quizzes():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('quizzes.html')

@app.route('/quiz')
def quiz_home():
    if 'user' not in session:
        return redirect(url_for('login'))
    return redirect(url_for('quizzes')) 

@app.route('/quiz/<int:lesson_id>')
def quiz(lesson_id):
    if 'user' not in session:
        return redirect(url_for('login'))

    # Loads the correct quiz HTML (quiz1.html, quiz2.html, etc.)
    return render_template(f'quiz{lesson_id}.html')

if __name__ == "__main__":
    app.run(debug=True)