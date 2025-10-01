from flask import Flask, render_template_string, request

app = Flask(__name__)

# ---------------- HTML Templates ----------------
index_html = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>SGPA Calculator</title>
  <style>
    body {
      margin: 0;
      height: 100vh;
      display: flex;
      justify-content: center;
      align-items: center;
      font-family: 'Poppins', sans-serif;
      background: linear-gradient(135deg, #667eea, #764ba2);
      overflow: hidden;
    }
    .bubbles span {
      position: absolute;
      bottom: -150px;
      width: 40px;
      height: 40px;
      background: rgba(255,255,255,0.2);
      border-radius: 50%;
      animation: rise 20s infinite ease-in;
    }
    @keyframes rise {
      0% { transform: translateY(0) scale(1); opacity: 1; }
      100% { transform: translateY(-1200px) scale(0.5); opacity: 0; }
    }
    .container {
      background: rgba(255, 255, 255, 0.15);
      padding: 35px;
      border-radius: 20px;
      box-shadow: 0 8px 30px rgba(0,0,0,0.3);
      width: 480px;
      text-align: center;
      backdrop-filter: blur(12px);
      animation: fadeIn 1s ease-in-out;
    }
    @keyframes fadeIn {
      from { opacity: 0; transform: translateY(-20px); }
      to { opacity: 1; transform: translateY(0); }
    }
    h1 {
      color: #fff;
      margin-bottom: 20px;
      font-size: 28px;
      text-shadow: 1px 1px 3px rgba(0,0,0,0.4);
    }
    label {
      display: block;
      margin: 10px 0 5px;
      text-align: left;
      font-weight: 600;
      color: #f1f1f1;
    }
    input {
      width: 95%;
      padding: 12px;
      margin-bottom: 15px;
      border: none;
      border-radius: 10px;
      outline: none;
      transition: 0.3s;
      font-size: 15px;
    }
    input:focus {
      box-shadow: 0 0 10px rgba(102,126,234,0.9);
      transform: scale(1.02);
    }
    button {
      background: linear-gradient(135deg, #667eea, #764ba2);
      color: white;
      padding: 12px 25px;
      border: none;
      border-radius: 15px;
      cursor: pointer;
      font-size: 16px;
      font-weight: bold;
      transition: all 0.3s ease;
      margin: 8px;
    }
    button:hover {
      transform: scale(1.05);
      box-shadow: 0 5px 20px rgba(0,0,0,0.2);
    }
    .add-btn { background: linear-gradient(135deg, #43e97b, #38f9d7); }
    .add-btn:hover { background: linear-gradient(135deg, #2bb673, #2ed9c3); }
  </style>
</head>
<body>
  <div class="bubbles">
    <span style="left:10%; width:25px; height:25px; animation-duration:18s;"></span>
    <span style="left:40%; width:40px; height:40px; animation-duration:22s;"></span>
    <span style="left:70%; width:30px; height:30px; animation-duration:20s;"></span>
    <span style="left:85%; width:50px; height:50px; animation-duration:25s;"></span>
  </div>
  <div class="container">
    <h1>🎓 SGPA Calculator</h1>
    <form action="/calculate" method="post">
      <div id="subjects-container">
        <div class="subject">
          <label>Credits:</label>
          <input type="number" name="credits" required>
          <label>Marks Obtained (out of 100):</label>
          <input type="number" name="marks" min="0" max="100" required>
        </div>
      </div>
      <button type="button" class="add-btn" onclick="addSubject()">+ Add Subject</button>
      <br>
      <button type="submit">🚀 Calculate SGPA</button>
    </form>
  </div>
<script>
function addSubject() {
  let container = document.getElementById("subjects-container");
  let div = document.createElement("div");
  div.classList.add("subject");
  div.innerHTML = `
      <label>Credits:</label>
      <input type="number" name="credits" required>
      <label>Marks Obtained (out of 100):</label>
      <input type="number" name="marks" min="0" max="100" required>
  `;
  container.appendChild(div);
}
</script>
</body>
</html>
"""

result_html = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>SGPA Result</title>
  <style>
    body {
      margin: 0;
      height: 100vh;
      display: flex;
      justify-content: center;
      align-items: center;
      font-family: 'Poppins', sans-serif;
      background: linear-gradient(135deg, #ff6a00, #ee0979);
    }
    .container {
      background: rgba(255, 255, 255, 0.15);
      padding: 45px;
      border-radius: 20px;
      box-shadow: 0 8px 30px rgba(0,0,0,0.4);
      text-align: center;
      width: 420px;
      backdrop-filter: blur(12px);
      animation: fadeIn 1s ease-in-out;
    }
    @keyframes fadeIn {
      from { opacity: 0; transform: translateY(-20px); }
      to { opacity: 1; transform: translateY(0); }
    }
    h1 {
      font-size: 26px;
      color: #fff;
      margin-bottom: 20px;
    }
    .score {
      font-size: 55px;
      font-weight: bold;
      color: #fff;
      margin: 20px 0;
      animation: pop 1s ease;
    }
    @keyframes pop {
      0% { transform: scale(0.5); opacity: 0; }
      100% { transform: scale(1); opacity: 1; }
    }
    a {
      display: inline-block;
      margin-top: 20px;
      padding: 12px 25px;
      background: linear-gradient(135deg, #667eea, #764ba2);
      color: white;
      text-decoration: none;
      border-radius: 12px;
      font-weight: bold;
      transition: 0.3s;
    }
    a:hover { transform: scale(1.05); }
  </style>
</head>
<body>
  <div class="container">
    <h1>Your SGPA 🎯</h1>
    <div class="score">{{ sgpa }}</div>
    <a href="/">🔄 Calculate Again</a>
  </div>
</body>
</html>
"""

# ---------------- Flask Routes ----------------
@app.route('/')
def home():
    return render_template_string(index_html)

def marks_to_grade(marks):
    if marks >= 90: return 10
    elif marks >= 80: return 9
    elif marks >= 70: return 8
    elif marks >= 60: return 7
    elif marks >= 50: return 6
    elif marks >= 40: return 5
    else: return 0

@app.route('/calculate', methods=['POST'])
def calculate():
    credits = request.form.getlist("credits")
    marks = request.form.getlist("marks")
    credits = [int(c) for c in credits if c]
    marks = [int(m) for m in marks if m]
    grades = [marks_to_grade(m) for m in marks]
    total_points = sum([c * g for c, g in zip(credits, grades)])
    total_credits = sum(credits)
    sgpa = round(total_points / total_credits, 2) if total_credits else 0
    return render_template_string(result_html, sgpa=sgpa)

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)