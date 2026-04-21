from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return "Claim ML API is running"

@app.route('/predict', methods=['GET'])
def predict():
    amount = float(request.args.get('amount', 0))
    plan = request.args.get('plan', '')
    service = request.args.get('service', '')

    # Simple rule-based prediction for now
    if plan == 'Standard' and service == 'HCP' and amount <= 3750:
        result = 'Likely Approved'
    elif amount <= 1000:
        result = 'Likely Approved'
    else:
        result = 'Needs Review'

    return jsonify({
        'amount': amount,
        'plan': plan,
        'service': service,
        'prediction': result
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
