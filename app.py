"""Data Analyst Portfolio - Harshada Borse
Run locally:  python app.py
Render start: gunicorn app:app
"""
import os
from datetime import datetime

from flask import Flask, jsonify, render_template_string

app = Flask(__name__)

GH = "https://github.com/Harshada1301"

PROFILE = {
    "name": "Harshada Borse",
    "title": "Data Analyst | SQL | Power BI | Python",
    "location": "Jalgaon, Maharashtra, India",
    "email": "harshada.ab09@gmail.com",
    "phone": "+91 9309903443",
    "github": GH,
    "linkedin": "https://www.linkedin.com/in/harshadaborse",
    "summary": (
        "Computer Science graduate with hands-on project experience in SQL, Power BI, Excel and Python "
        "for business analytics and reporting. I turn business questions into data models, dashboards and "
        "actionable insights, with added experience in machine learning and LLM-based analytics automation."
    ),
    "education": {
        "degree": "B.E. in Computer Science",
        "school": "SSBT COET, Jalgaon",
        "period": "Graduated Aug 2023",
        "cgpa": "80%",
        "coursework": [],
    },
    "experience": [],
    "projects": [
        {
            "name": "Sales Analysis Using Python",
            "type": "Data Analysis | EDA & Visualization",
            "stack": ["Python", "Pandas", "Matplotlib"],
            "desc": "Analyzed retail sales data to find monthly sales trends, category-wise profit and top-performing regions, and presented the insights through clear visualizations.",
            "github": "",
            "demo": "",
        },
        {
            "name": "Data Analysis Agent",
            "type": "GenAI | LLM Agent",
            "stack": ["Python", "LangChain", "Google Gemini API", "Pandas"],
            "desc": "LLM-powered agent that converts plain-English business questions into Pandas analysis and charts on the Superstore Sales dataset, automating repetitive reporting.",
            "github": GH + "/data-analysis-agent",
            "demo": "",
        },
        {
            "name": "Customer Churn Prediction",
            "type": "Classification | Logistic Regression, KNN, XGBoost",
            "stack": ["Python", "Pandas", "Scikit-learn", "XGBoost"],
            "desc": "Cleaned and preprocessed customer data, then trained and compared classification models (Logistic Regression, Decision Tree, KNN, XGBoost) to predict churn and identify key factors affecting retention.",
            "github": GH + "/customer-churn-prediction",
            "demo": "",
        },
        {
            "name": "Student Management System",
            "type": "Application | CRUD System",
            "stack": ["Python"],
            "desc": "Application for adding, viewing and managing student records in one place.",
            "github": GH + "/student-management-system",
            "demo": "",
        },
    ],
    # Machine-learning models deployed as live web apps on Render
    "apps": [
        {"name": "Logistic Regression", "kind": "Classification",
         "github": GH + "/logistic_regression", "demo": "https://logistic-regression-yyr6.onrender.com/"},
        {"name": "Decision Tree", "kind": "Classification",
         "github": GH + "/DecisionTree", "demo": "https://decisiontree-3-thv9.onrender.com/"},
        {"name": "XGBoost", "kind": "Classification",
         "github": GH + "/XGBOOST", "demo": "https://xgboost-b6nj.onrender.com/"},
        {"name": "K-Nearest Neighbors", "kind": "Classification",
         "github": GH + "/KNNalgorithms_deploy", "demo": "https://knnalgorithms-deploy-2.onrender.com/"},
        {"name": "Support Vector Machine", "kind": "Classification",
         "github": GH + "/SVMproject", "demo": "https://svmproject-4.onrender.com/"},
        {"name": "Linear Regression", "kind": "Regression",
         "github": GH + "/linearregression", "demo": "https://linearregression-58ws.onrender.com/"},
    ],
    "skills": {
        "BI & Reporting": ["Power BI", "Power Query", "Excel", "PowerPoint", "Data Visualization"],
        "Databases": ["SQL", "MySQL", "Data Modeling", "JOINs", "Subqueries", "Aggregations"],
        "Data Analysis": ["Python", "Pandas", "NumPy", "Matplotlib", "EDA", "Data Cleaning"],
        "ML & GenAI": ["Scikit-learn", "XGBoost", "LangChain", "Google Gemini API"],
        "Tools": ["Git", "GitHub", "Jupyter Notebook", "Google Colab"],
    },
    "workflow": [
        ("01", "Requirements", "Business questions"),
        ("02", "Data Cleaning", "Pandas, SQL"),
        ("03", "Modeling", "Joins, measures"),
        ("04", "Analysis", "EDA, ML models"),
        ("05", "Visualization", "Power BI, charts"),
        ("06", "Insights", "Reports, decisions"),
    ],
    "certifications": [
        "SQL: 0 to Hero Bootcamp (Udemy)",
    ],
    "languages": ["English", "Hindi", "Marathi"],
}

PAGE = """
<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{ p.name }} | Data Analyst Portfolio</title>
<meta name="description" content="{{ p.name }} - Data Analyst skilled in SQL, Power BI and Python. Projects, live ML apps and contact details.">
<meta property="og:title" content="{{ p.name }} | Data Analyst Portfolio">
<meta property="og:description" content="SQL, Power BI, Python, machine learning and GenAI projects.">
<meta property="og:type" content="website">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>&#128202;</text></svg>">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600&family=Poppins:wght@300;400;600;700&display=swap" rel="stylesheet">
<script>try{document.documentElement.dataset.theme=localStorage.getItem('theme')||'dark'}catch(e){}</script>
<style>
  :root[data-theme="dark"] { --bg:#0d1117; --panel:#161b22; --line:#30363d; --ink:#e6edf3; --mut:#8b949e;
    --a1:#58a6ff; --a2:#3fb950; --a3:#d2a8ff; --a4:#ffa657; --nav:rgba(13,17,23,.85); --hero:var(--ink); --shadow:none; }
  :root[data-theme="gradient"] { --bg:linear-gradient(135deg,#667eea,#764ba2 55%,#f093fb); --panel:rgba(255,255,255,.95);
    --line:#e8e8f5; --ink:#1f2340; --mut:#6b6f8d; --a1:#5468d4; --a2:#764ba2; --a3:#764ba2; --a4:#c0392b;
    --nav:rgba(31,35,64,.45); --hero:#fff; --shadow:0 10px 30px rgba(0,0,0,.15); }
  * { box-sizing:border-box; margin:0; padding:0; }
  html { scroll-behavior:smooth; scroll-padding-top:70px; }
  body { font-family:'Poppins',system-ui,sans-serif; color:var(--ink); background:var(--bg); background-attachment:fixed; min-height:100vh; line-height:1.6; }
  .mono { font-family:'JetBrains Mono',ui-monospace,monospace; }
  :focus-visible { outline:2px solid var(--a4); outline-offset:3px; }
  nav { position:sticky; top:0; z-index:10; display:flex; justify-content:center; flex-wrap:wrap; gap:4px; padding:10px;
        backdrop-filter:blur(10px); background:var(--nav); border-bottom:1px solid var(--line); }
  nav a { color:var(--hero); text-decoration:none; padding:6px 12px; border-radius:6px; font-size:.82rem; font-family:'JetBrains Mono',monospace; }
  nav a:hover { background:rgba(128,128,128,.25); }
  #themeBtn { position:fixed; right:16px; bottom:16px; z-index:20; border:0; cursor:pointer; padding:10px 16px; border-radius:30px;
        font:600 .85rem 'Poppins'; color:#fff; background:linear-gradient(90deg,#667eea,#764ba2); box-shadow:0 4px 14px rgba(0,0,0,.4); }
  header { max-width:1000px; margin:0 auto; padding:50px 20px 30px; display:grid; grid-template-columns:auto 1fr; gap:28px; align-items:center; color:var(--hero); }
  .avatar { width:170px; height:170px; border-radius:50%; object-fit:cover; object-position:center 20%; border:4px solid var(--a1); box-shadow:0 0 25px rgba(88,166,255,.45); }
  header h1 { font-size:clamp(1.9rem,5vw,3rem); line-height:1.15; }
  .role { font-size:1.15rem; margin:8px 0; color:var(--a2); min-height:1.6em; }
  :root[data-theme="gradient"] .role { color:#fff; opacity:.95; }
  .cursor { display:inline-block; width:9px; height:1.1em; background:currentColor; vertical-align:-3px; animation:blink 1s steps(1) infinite; }
  @keyframes blink { 50% { opacity:0; } }
  .btns { margin-top:16px; display:flex; gap:10px; flex-wrap:wrap; }
  .btn { padding:9px 20px; border-radius:8px; text-decoration:none; font-weight:600; font-size:.85rem; background:var(--a1); color:#0d1117; border:2px solid var(--a1); }
  .btn.ghost { background:transparent; color:var(--hero); border-color:var(--hero); }
  .btn:hover { opacity:.85; }
  :root[data-theme="gradient"] .btn { background:#fff; color:#764ba2; border-color:#fff; }
  :root[data-theme="gradient"] .btn.ghost { background:transparent; color:#fff; }
  main { max-width:1000px; margin:0 auto; padding:0 20px 80px; }
  .cell { background:var(--panel); border:1px solid var(--line); border-radius:12px; margin-bottom:22px; box-shadow:var(--shadow); overflow:hidden; }
  .cell-head { display:flex; align-items:center; gap:12px; padding:10px 18px; border-bottom:1px solid var(--line); font-size:.8rem; color:var(--mut); }
  .cell-head .in { color:var(--a1); font-weight:600; }
  .cell-head .kw { color:var(--a3); }
  .cell-body { padding:22px; }
  h2 { font-size:1.3rem; margin-bottom:14px; }
  .grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(240px,1fr)); gap:16px; }
  .card { border:1px solid var(--line); border-radius:10px; padding:18px; transition:.25s; }
  .card:hover { transform:translateY(-4px); border-color:var(--a1); }
  .card h3 { font-size:1.02rem; margin-bottom:4px; }
  .muted { color:var(--mut); font-size:.85rem; }
  .tag { display:inline-block; margin:4px 4px 0 0; padding:3px 11px; border-radius:20px; font-size:.75rem; font-family:'JetBrains Mono',monospace;
         color:var(--a1); border:1px solid var(--a1); }
  .badge { display:inline-block; padding:3px 10px; border-radius:6px; font-size:.72rem; color:#fff; background:linear-gradient(90deg,#3b7dd8,#2e8b57); margin-bottom:8px; }
  .live { display:inline-flex; align-items:center; gap:6px; font-size:.72rem; color:var(--a2); }
  .live::before { content:''; width:8px; height:8px; border-radius:50%; background:var(--a2); }
  .stat { text-align:center; } .stat b { display:block; font-size:1.9rem; color:var(--a2); font-family:'JetBrains Mono',monospace; }
  ul { padding-left:20px; margin-top:8px; } li { margin-bottom:6px; font-size:.92rem; }
  a { color:var(--a1); }
  .links { margin-top:14px; display:flex; gap:14px; flex-wrap:wrap; font-size:.88rem; }
  .bar { display:flex; align-items:center; gap:10px; margin:10px 0; font-size:.82rem; }
  .bar span:first-child { width:110px; flex:none; } .bar i { display:block; height:12px; border-radius:6px; background:linear-gradient(90deg,var(--a1),var(--a3)); }
  .out { margin-top:14px; padding:12px 16px; border-radius:8px; background:rgba(128,128,128,.12); font-size:.82rem; border-left:3px solid var(--a2); }
  #net { position:fixed; inset:0; z-index:0; pointer-events:none; opacity:.5; }
  nav, header, main, footer { position:relative; z-index:1; } nav { position:sticky; }
  table.df { width:100%; border-collapse:collapse; font-family:'JetBrains Mono',monospace; font-size:.78rem; margin-bottom:20px; }
  .tblwrap { overflow-x:auto; }
  table.df th { text-align:left; padding:8px 12px; border-bottom:2px solid var(--a1); color:var(--a3); white-space:nowrap; }
  table.df td { padding:8px 12px; border-bottom:1px solid var(--line); white-space:nowrap; }
  table.df td:first-child { color:var(--mut); } table.df tr:hover td { background:rgba(128,128,128,.12); }
  .flow { display:grid; grid-template-columns:repeat(auto-fit,minmax(135px,1fr)); gap:10px; }
  .step { position:relative; border:1px solid var(--line); border-radius:10px; padding:14px 12px; }
  .step b { font-family:'JetBrains Mono',monospace; color:var(--a2); font-size:1.1rem; display:block; }
  .step h4 { font-size:.9rem; margin:2px 0; }
  .step:not(:last-child)::after { content:'\\2192'; position:absolute; right:-9px; top:40%; color:var(--a1); z-index:2; font-size:1rem; }
  footer { text-align:center; color:var(--hero); padding:24px; opacity:.85; font-size:.8rem; }
  @media (max-width:680px){ header { grid-template-columns:1fr; text-align:center; justify-items:center; } .btns{justify-content:center;} .step::after{display:none;} }
  @media (prefers-reduced-motion:reduce){ *{ animation:none!important; transition:none!important; scroll-behavior:auto!important; } }
</style>
</head>
<body>
<canvas id="net" aria-hidden="true"></canvas>
<nav>
  <a href="#about">about</a>{% if p.experience %}<a href="#experience">experience</a>{% endif %}<a href="#projects">projects</a><a href="#apps">live-apps</a><a href="#workflow">workflow</a>
  <a href="#skills">skills</a><a href="#certs">certs</a><a href="#contact">contact</a>
</nav>
<button id="themeBtn" onclick="toggleTheme()" aria-label="Switch colour theme">Switch theme</button>

<header>
  <img class="avatar" src="{{ url_for('static', filename='profile.png') }}" alt="Portrait of {{ p.name }}" onerror="this.style.display='none';this.parentNode.style.gridTemplateColumns='1fr'">
  <div>
    <p class="mono muted" style="color:var(--a3)">SELECT * FROM insights; &nbsp;-- hello, world</p>
    <h1>{{ p.name }}</h1>
    <p class="role mono"><span id="typed"></span><span class="cursor"></span></p>
    <p class="muted" style="color:var(--hero);opacity:.8">&#128205; {{ p.location }} &middot; {{ p.education.degree }}</p>
    <div class="btns">
      <a class="btn" href="#projects">View Projects</a>
      <a class="btn ghost" href="#apps">Live ML Apps</a>
      {% if p.github %}<a class="btn ghost" href="{{ p.github }}" target="_blank" rel="noopener">GitHub</a>{% endif %}
      {% if p.linkedin %}<a class="btn ghost" href="{{ p.linkedin }}" target="_blank" rel="noopener">LinkedIn</a>{% endif %}
      <a class="btn ghost" href="mailto:{{ p.email }}">Email</a>
    </div>
  </div>
</header>

<main>
  <div class="cell" id="about">
    <div class="cell-head mono"><span class="in">In [1]:</span><span><span class="kw">print</span>(about_me)</span></div>
    <div class="cell-body">
      <h2>About Me</h2>
      <p>{{ p.summary }}</p>
      <div class="grid" style="margin-top:18px">
        <div class="card stat"><b>{{ p.education.cgpa }}</b><span class="muted">B.E. score</span></div>
        <div class="card stat"><b>{{ p.projects|length + p.apps|length }}</b><span class="muted">projects</span></div>
        <div class="card stat"><b>{{ n_skills }}</b><span class="muted">skills</span></div>
        <div class="card stat"><b>{{ p.apps|length }}</b><span class="muted">live ML apps</span></div>
      </div>
      <h3 style="margin-top:22px">&#127891; {{ p.education.degree }}</h3>
      <p class="muted">{{ p.education.school }} &middot; {{ p.education.period }}</p>
      <div>{% for c in p.education.coursework %}<span class="tag">{{ c }}</span>{% endfor %}</div>
      <p class="muted" style="margin-top:10px">HSC (Science), Chhatrapati Shivaji Junior College, Jalgaon &middot; 2019 &middot; 63%</p>
    </div>
  </div>

  {% if p.experience %}
  <div class="cell" id="experience">
    <div class="cell-head mono"><span class="in">In [2]:</span><span>experience.<span class="kw">head</span>()</span></div>
    <div class="cell-body">
      <h2>Experience</h2>
      {% for e in p.experience %}
      <h3>{{ e.role }} &middot; {{ e.org }}</h3>
      <p class="muted">{{ e.period }} &middot; {{ e.mode }}</p>
      <ul>{% for pt in e.points %}<li>{{ pt }}</li>{% endfor %}</ul>
      {% endfor %}
    </div>
  </div>
  {% endif %}

  <div class="cell" id="projects">
    <div class="cell-head mono"><span class="in">In [3]:</span><span>projects.<span class="kw">head</span>()</span></div>
    <div class="cell-body">
      <h2>Projects</h2>
      <div class="tblwrap"><table class="df">
        <tr><th></th><th>project</th><th>task</th><th>focus</th><th>tools</th></tr>
        {% for pr in p.projects %}<tr><td>{{ loop.index0 }}</td><td>{{ pr.name }}</td><td>{{ pr.type.split(' | ')[0] }}</td><td>{{ pr.type.split(' | ')[1] }}</td><td>{{ pr.stack[:3]|join(', ') }}</td></tr>{% endfor %}
      </table></div>
      <div class="grid">
        {% for pr in p.projects %}
        <div class="card">
          <span class="badge mono">{{ pr.type }}</span>
          <h3>{{ pr.name }}</h3>
          <p style="margin:10px 0;font-size:.9rem">{{ pr.desc }}</p>
          <div>{% for t in pr.stack %}<span class="tag">{{ t }}</span>{% endfor %}</div>
          <p class="links">
            {% if pr.demo %}<a href="{{ pr.demo }}" target="_blank" rel="noopener"><b>&#9654; Live Demo</b></a>{% endif %}
            {% if pr.github %}<a href="{{ pr.github }}" target="_blank" rel="noopener">GitHub &rarr;</a>{% endif %}
          </p>
        </div>
        {% endfor %}
      </div>
    </div>
  </div>

  <div class="cell" id="apps">
    <div class="cell-head mono"><span class="in">In [4]:</span><span>models.<span class="kw">deploy</span>(platform="render")</span></div>
    <div class="cell-body">
      <h2>Live Machine Learning Apps</h2>
      <p class="muted" style="margin-bottom:16px">Each model is trained in Python and deployed as a working web app. The first load can take up to a minute while the free server wakes up.</p>
      <div class="grid">
        {% for a in p.apps %}
        <div class="card">
          <span class="live mono">live</span>
          <h3 style="margin-top:6px">{{ a.name }}</h3>
          <p class="muted">{{ a.kind }}</p>
          <p class="links">
            <a href="{{ a.demo }}" target="_blank" rel="noopener"><b>&#9654; Open app</b></a>
            <a href="{{ a.github }}" target="_blank" rel="noopener">Code &rarr;</a>
          </p>
        </div>
        {% endfor %}
      </div>
    </div>
  </div>

  <div class="cell" id="workflow">
    <div class="cell-head mono"><span class="in">In [5]:</span><span>workflow.<span class="kw">run</span>()</span></div>
    <div class="cell-body">
      <h2>My Analytics Workflow</h2>
      <div class="flow">
        {% for n,t,d in p.workflow %}<div class="step"><b>{{ n }}</b><h4>{{ t }}</h4><span class="muted">{{ d }}</span></div>{% endfor %}
      </div>
    </div>
  </div>

  <div class="cell" id="skills">
    <div class="cell-head mono"><span class="in">In [6]:</span><span>skills.<span class="kw">value_counts</span>()</span></div>
    <div class="cell-body">
      <h2>Technical Skills</h2>
      {% set mx = p.skills.values()|map('length')|max %}
      {% for cat, items in p.skills.items() %}
      <div class="bar"><span class="mono">{{ cat }}</span><i style="width:{{ (items|length / mx * 60)|round|int }}%"></i><span class="muted">{{ items|length }}</span></div>
      {% endfor %}
      <div class="grid" style="margin-top:16px">
        {% for cat, items in p.skills.items() %}
        <div class="card"><h3>{{ cat }}</h3>{% for i in items %}<span class="tag">{{ i }}</span>{% endfor %}</div>
        {% endfor %}
      </div>
      <div class="out mono">Out[6]: {{ p.skills.values()|map('length')|sum }} skills across {{ p.skills|length }} categories</div>
    </div>
  </div>

  <div class="cell" id="certs">
    <div class="cell-head mono"><span class="in">In [7]:</span><span>certifications</span></div>
    <div class="cell-body"><h2>Certifications</h2>
      <ul>{% for c in p.certifications %}<li>{{ c }}</li>{% endfor %}</ul></div>
  </div>

  <div class="cell" id="contact">
    <div class="cell-head mono"><span class="in">In [8]:</span><span>contact.<span class="kw">send</span>()</span></div>
    <div class="cell-body"><h2>Get In Touch</h2>
      <p>&#9993; <a href="mailto:{{ p.email }}">{{ p.email }}</a></p>
      <p>&#128222; <a href="tel:{{ p.phone|replace(' ', '') }}">{{ p.phone }}</a></p>
      <p>&#128205; {{ p.location }}</p>
      <p>&#127760; {{ p.languages|join(', ') }}</p>
      <p class="links">
        <a href="{{ p.linkedin }}" target="_blank" rel="noopener">LinkedIn &rarr;</a>
        <a href="{{ p.github }}" target="_blank" rel="noopener">GitHub &rarr;</a>
      </p></div>
  </div>
</main>

<footer class="mono">&copy; {{ year }} {{ p.name }} &middot; built with Flask</footer>

<script>
  function toggleTheme(){
    var r=document.documentElement, t=r.dataset.theme==='dark'?'gradient':'dark';
    r.dataset.theme=t; try{localStorage.setItem('theme',t)}catch(e){}
  }
  var roles=['Data Analyst','SQL & Power BI Developer','Python Programmer','Dashboard Builder'], ri=0, ci=0, del=false, el=document.getElementById('typed');
  var still=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(still){ el.textContent=roles[0]; } else (function tick(){
    var w=roles[ri];
    el.textContent=w.slice(0,ci);
    if(!del && ci<w.length){ci++; return setTimeout(tick,80);}
    if(!del){del=true; return setTimeout(tick,1400);}
    if(ci>0){ci--; return setTimeout(tick,40);}
    del=false; ri=(ri+1)%roles.length; setTimeout(tick,300);
  })();

  if(!still) (function(){
    var c=document.getElementById('net'), x=c.getContext('2d'), N=[], W, H;
    function size(){ W=c.width=innerWidth; H=c.height=innerHeight; }
    size(); addEventListener('resize', size);
    for(var i=0;i<55;i++) N.push({x:Math.random()*innerWidth,y:Math.random()*innerHeight,vx:(Math.random()-.5)*.4,vy:(Math.random()-.5)*.4});
    (function draw(){
      var col=getComputedStyle(document.documentElement).getPropertyValue('--a1').trim()||'#58a6ff';
      x.clearRect(0,0,W,H); x.fillStyle=col; x.strokeStyle=col;
      N.forEach(function(a,i){
        a.x+=a.vx; a.y+=a.vy; if(a.x<0||a.x>W)a.vx*=-1; if(a.y<0||a.y>H)a.vy*=-1;
        x.beginPath(); x.arc(a.x,a.y,2,0,6.3); x.fill();
        for(var j=i+1;j<N.length;j++){ var b=N[j], d=Math.hypot(a.x-b.x,a.y-b.y);
          if(d<130){ x.globalAlpha=1-d/130; x.beginPath(); x.moveTo(a.x,a.y); x.lineTo(b.x,b.y); x.stroke(); x.globalAlpha=1; } }
      });
      requestAnimationFrame(draw);
    })();
  })();
</script>
</body>
</html>
"""


@app.route("/")
def home():
    n_skills = sum(len(v) for v in PROFILE["skills"].values())
    return render_template_string(PAGE, p=PROFILE, year=datetime.now().year, n_skills=n_skills)


@app.route("/api/portfolio")
def api_portfolio():
    return jsonify(PROFILE)


@app.route("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
