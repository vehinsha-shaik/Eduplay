const questions = [
    { q: "What is output of print(2+3)?", options: ["4", "5", "6"], answer: "5" },
    { q: "Which keyword is used for function in Python?", options: ["func", "define", "def"], answer: "def" },
    { q: "Which data type stores true/false?", options: ["int", "bool", "str"], answer: "bool" },
    { q: "What symbol is used for comments?", options: ["//", "#", "/*"], answer: "#" },
    { q: "Which loop runs fixed times?", options: ["while", "for", "if"], answer: "for" },
    { q: "Python file extension?", options: [".java", ".py", ".html"], answer: ".py" },
    { q: "Which is mutable?", options: ["tuple", "list", "string"], answer: "list" }
];

let selectedQuestions = questions.sort(() => 0.5 - Math.random()).slice(0, 5);
let index = 0;
let score = 0;

function loadQuestion() {
    if (index >= selectedQuestions.length) {
        document.getElementById("quiz").innerHTML =
            `<h2>Score: ${score}/5 🎉</h2>`;
        return;
    }

    let q = selectedQuestions[index];
    let html = `<h3>${q.q}</h3>`;
    q.options.forEach(opt => {
        html += `<button onclick="checkAnswer('${opt}')">${opt}</button><br>`;
    });
    document.getElementById("quiz").innerHTML = html;
}

function checkAnswer(ans) {
    const quizDiv = document.getElementById("quiz");
    
    if (ans === selectedQuestions[index].answer) {
        score++;
        // Briefly highlight background green
        quizDiv.style.background = "rgba(0, 255, 0, 0.1)"; 
    } else {
        // Briefly highlight background red
        quizDiv.style.background = "rgba(255, 0, 0, 0.1)";
    }

    index++;
    // Add a tiny delay so the user sees the color flash
    setTimeout(() => {
        quizDiv.style.background = "transparent";
        loadQuestion();
    }, 400);
}
window.onload = loadQuestion;