from flask import Flask, render_template, request

app = Flask(__name__)


def score_incident(record_count: int, data_types: str, encrypted: str):
    score = 0
    lowered = data_types.lower()
    if record_count > 100000:
        score += 30
    elif record_count > 10000:
        score += 20
    else:
        score += 10

    if 'ssn' in lowered or 'health' in lowered or 'biometric' in lowered:
        score += 30
    elif 'email' in lowered or 'address' in lowered:
        score += 15

    if encrypted == 'no':
        score += 25

    severity = 'High' if score >= 60 else 'Medium' if score >= 35 else 'Low'
    guidance = 'Escalate legal/security review and evaluate regulator notice timelines.' if severity == 'High' else 'Investigate scope and preserve evidence.'
    steps = [
        'Contain affected systems and preserve forensic evidence.',
        'Confirm impacted data categories and estimate affected population.',
        'Coordinate legal, security, privacy, and communications stakeholders.',
        'Assess notification obligations and prepare incident documentation.',
        'Capture remediation actions and post-incident lessons learned.',
    ]
    return {'score': score, 'severity': severity, 'notification_guidance': guidance, 'steps': steps}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/simulate', methods=['POST'])
def simulate():
    incident_name = request.form['incident_name']
    result = score_incident(int(request.form['record_count']), request.form['data_types'], request.form['encrypted'])
    result['incident_name'] = incident_name
    return render_template('result.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)
