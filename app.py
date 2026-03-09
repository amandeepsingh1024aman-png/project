from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import google.generativeai as genai

app = Flask(__name__, static_folder='project')
CORS(app, resources={r"/api/*": {"origins": "*"}})

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def analyze_finances(income, expenses, savings, debt):
    """Analyze financial health based on input parameters"""
    savings_rate = ((income - expenses) / income * 100) if income > 0 else 0
    debt_ratio = (debt / income * 100) if income > 0 else 0
    
    return {
        "savings_rate": round(savings_rate, 2),
        "debt_ratio": round(debt_ratio, 2)
    }

def get_financial_advice(income, expenses, savings, debt, goal):
    """Get AI-powered financial advice using Gemini"""
    model = genai.GenerativeModel('gemini-pro')
    
    prompt = f"""You are a smart financial planning advisor. Based on the following financial information, provide personalized advice:
    
    - Monthly Income: ₹{income}
    - Monthly Expenses: ₹{expenses}
    - Current Savings: ₹{savings}
    - Total Debt: ₹{debt}
    - Financial Goal: {goal}
    
    Please provide practical and actionable financial advice. Keep it concise but informative."""
    
    response = model.generate_content(prompt)
    return response.text

# Serve the HTML file
@app.route('/')
def index():
    return send_from_directory('project', 'index.html')

@app.route('/<path:filename>')
def serve_static(filename):
    return send_from_directory('project', filename)

@app.route('/api/analyze', methods=['POST'])
def analyze():
    data = request.json
    
    income = float(data.get('income', 0))
    expenses = float(data.get('expenses', 0))
    savings = float(data.get('savings', 0))
    debt = float(data.get('debt', 0))
    goal = data.get('goal', '')
    
    analysis = analyze_finances(income, expenses, savings, debt)
    
    try:
        advice = get_financial_advice(income, expenses, savings, debt, goal)
    except Exception as e:
        advice = f"Unable to get AI advice. Please check your Gemini API key. Error: {str(e)}"
    
    return jsonify({
        'savings_rate': analysis['savings_rate'],
        'debt_ratio': analysis['debt_ratio'],
        'advice': advice
    })

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    app.run(debug=True, port=5000, host='0.0.0.0')

