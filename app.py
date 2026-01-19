from flask import Flask, request, render_template_string
import pickle
from sklearn.linear_model import LogisticRegression

app = Flask(__name__)

# بيانات التدريب البسيطة
X = [[5,1],[10,2],[3,10],[15,1],[4,7],[12,2],[6,5],[20,1],[8,3],[2,14]]
y = [2,2,0,2,0,1,1,2,1,0]

model = LogisticRegression()
model.fit(X, y)

# حفظ النموذج تلقائيًا
pickle.dump(model, open("model.pkl", "wb"))

# تحميل النموذج
model = pickle.load(open("model.pkl","rb"))

tasks = []

HTML = """
<h2>📋 قائمة مهام ذكية</h2>
<form method="post">
المهمة: <input name="task"><br><br>
الأيام المتبقية: <input name="days"><br><br>
<button type="submit">إضافة</button>
</form>
<hr>
<h3>المهام:</h3>
{% for t in tasks %}
<p>🔹 {{t['task']}} | {{t['days']}} أيام | الأولوية: <b>{{t['priority']}}</b></p>
{% endfor %}
"""

@app.route("/", methods=["GET","POST"])
def index():
    if request.method=="POST":
        task = request.form["task"]
        days = int(request.form["days"])
        length = len(task.split())
        pred = model.predict([[length, days]])[0]
        priority_map = {0:"منخفضة",1:"متوسطة",2:"عالية"}
        priority = priority_map[pred]
        tasks.append({"task":task, "days":days, "priority":priority})
    return render_template_string(HTML, tasks=tasks)

if __name__=="__main__":
    app.run(debug=True)
