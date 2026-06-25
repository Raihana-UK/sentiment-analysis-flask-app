from flask import Flask, render_template_string, request
from textblob import TextBlob

app = Flask(__name__)

HTML = '''
<!doctype html>
<html>
<body style="font-family: Arial; text-align: center; margin-top: 50px;">
    <h1>Sentiment Analysis Web App</h1>
    <form method="post">
        <input name="text" style="width: 300px; padding: 10px;" placeholder="Enter text">
        <button type="submit">Analyze</button>
    </form>
    {% if result %}
        <h2>Result: {{ result }}</h2>
        <p>Polarity: {{ polarity }}</p>
    {% endif %}
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def index():
    result = polarity = None
    if request.method == 'POST':
        text = request.form['text']
        score = TextBlob(text).sentiment.polarity
        if score > 0: result = "Positive 😊"
        elif score < 0: result = "Negative 😞"
        else: result = "Neutral 😐"
        polarity = round(score, 2)
    return render_template_string(HTML, result=result, polarity=polarity)

if __name__ == '__main__':
    app.run(debug=True)