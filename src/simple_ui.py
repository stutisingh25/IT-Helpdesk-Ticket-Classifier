import sys
sys.path.append("D:/projects/mrc ai/src")

from flask import Flask, render_template_string, request, jsonify
from classify_script import classify_ticket

app = Flask(__name__)

# HTML template for the UI
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>IT Helpdesk Ticket Classifier</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        
        .container {
            max-width: 600px;
            margin: 0 auto;
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            padding: 40px;
        }
        
        h1 {
            color: #667eea;
            text-align: center;
            margin-bottom: 5px;
            font-size: 2em;
        }
        
        .subtitle {
            text-align: center;
            color: #666;
            margin-bottom: 30px;
            font-size: 1em;
        }
        
        .input-section {
            margin-bottom: 20px;
        }
        
        label {
            display: block;
            margin-bottom: 10px;
            color: #333;
            font-weight: bold;
        }
        
        textarea {
            width: 100%;
            height: 100px;
            padding: 15px;
            border: 2px solid #ddd;
            border-radius: 10px;
            font-size: 16px;
            resize: vertical;
            font-family: inherit;
        }
        
        textarea:focus {
            outline: none;
            border-color: #667eea;
        }
        
        .button-group {
            display: flex;
            gap: 10px;
            margin-bottom: 15px;
            flex-wrap: wrap;
        }
        
        button {
            flex: 1;
            min-width: 100px;
            padding: 10px 15px;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            font-size: 13px;
            font-weight: bold;
            transition: all 0.3s;
        }
        
        .classify-btn {
            background: #667eea;
            color: white;
            flex: 2;
            font-size: 16px;
        }
        
        .classify-btn:hover {
            background: #5568d3;
        }
        
        .example-btn {
            background: #f0f0f0;
            color: #333;
        }
        
        .example-btn:hover {
            background: #e0e0e0;
        }
        
        .result-section {
            background: #f8f9fa;
            border-radius: 15px;
            padding: 20px;
            margin-top: 20px;
            display: none;
        }
        
        .result-section.show {
            display: block;
        }
        
        .result-header {
            font-size: 1.5em;
            color: #667eea;
            margin-bottom: 10px;
            text-align: center;
        }
        
        .confidence {
            text-align: center;
            font-size: 1.1em;
            color: #28a745;
            margin-bottom: 15px;
            font-weight: bold;
        }
        
        .probabilities {
            margin-top: 15px;
        }
        
        .prob-item {
            display: flex;
            align-items: center;
            margin-bottom: 8px;
        }
        
        .prob-label {
            width: 140px;
            font-weight: bold;
            color: #333;
            font-size: 14px;
        }
        
        .prob-bar {
            flex: 1;
            height: 20px;
            background: #e0e0e0;
            border-radius: 10px;
            overflow: hidden;
            margin: 0 10px;
        }
        
        .prob-fill {
            height: 100%;
            background: linear-gradient(90deg, #667eea, #764ba2);
            border-radius: 10px;
        }
        
        .prob-value {
            width: 50px;
            text-align: right;
            font-weight: bold;
            color: #667eea;
            font-size: 14px;
        }
        
        .loading {
            text-align: center;
            padding: 15px;
            color: #667eea;
            font-weight: bold;
        }
        
        .error {
            background: #f8d7da;
            color: #721c24;
            padding: 15px;
            border-radius: 10px;
            margin-top: 20px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🎫 IT Ticket Classifier</h1>
        <p class="subtitle">Enter your IT support ticket below</p>
        
        <div class="input-section">
            <label for="ticketInput">Ticket Description:</label>
            <textarea id="ticketInput" placeholder="e.g., My laptop won't connect to WiFi"></textarea>
            
            <div class="button-group">
                <button class="example-btn" onclick="setExample('My laptop won'\''t connect to WiFi')">Network</button>
                <button class="example-btn" onclick="setExample('Forgot my password')">Password</button>
                <button class="example-btn" onclick="setExample('Printer not printing')">Hardware</button>
            </div>
            
            <button class="classify-btn" onclick="classifyTicket()">🚀 Classify</button>
        </div>
        
        <div id="resultSection" class="result-section">
            <div id="loading" class="loading" style="display: none;">Analyzing...</div>
            <div id="error" class="error" style="display: none;"></div>
            <div id="resultContent">
                <div class="result-header" id="predictedCategory"></div>
                <div class="confidence" id="confidence"></div>
                
                <div class="probabilities" id="probabilities"></div>
            </div>
        </div>
    </div>
    
    <script>
        function setExample(text) {
            document.getElementById('ticketInput').value = text;
        }
        
        async function classifyTicket() {
            const ticketText = document.getElementById('ticketInput').value.trim();
            
            if (!ticketText) {
                alert('Please enter a ticket text to classify.');
                return;
            }
            
            const resultSection = document.getElementById('resultSection');
            const loading = document.getElementById('loading');
            const error = document.getElementById('error');
            const resultContent = document.getElementById('resultContent');
            
            resultSection.classList.add('show');
            loading.style.display = 'block';
            error.style.display = 'none';
            resultContent.style.display = 'none';
            
            try {
                const response = await fetch('/classify', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({ ticket: ticketText })
                });
                
                const data = await response.json();
                
                loading.style.display = 'none';
                
                if (data.error) {
                    error.textContent = data.error;
                    error.style.display = 'block';
                } else {
                    document.getElementById('predictedCategory').textContent = 
                        '🎯 ' + data.predicted_category;
                    document.getElementById('confidence').textContent = 
                        'Confidence: ' + (data.confidence * 100).toFixed(1) + '%';
                    
                    const sortedProbs = Object.entries(data.all_probabilities)
                        .sort((a, b) => b[1] - a[1]);
                    
                    const probsHtml = sortedProbs.map(([category, prob]) => `
                        <div class="prob-item">
                            <div class="prob-label">${category}</div>
                            <div class="prob-bar">
                                <div class="prob-fill" style="width: ${prob * 100}%"></div>
                            </div>
                            <div class="prob-value">${(prob * 100).toFixed(1)}%</div>
                        </div>
                    `).join('');
                    
                    document.getElementById('probabilities').innerHTML = probsHtml;
                    resultContent.style.display = 'block';
                }
            } catch (err) {
                loading.style.display = 'none';
                error.textContent = 'Error: ' + err.message;
                error.style.display = 'block';
            }
        }
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

@app.route('/classify', methods=['POST'])
def classify():
    try:
        data = request.get_json()
        ticket_text = data.get('ticket', '')
        
        if not ticket_text:
            return jsonify({'error': 'No ticket text provided'}), 400
        
        result = classify_ticket(ticket_text)
        
        if 'error' in result:
            return jsonify(result), 500
        
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("Starting simple web UI...")
    print("Open your browser to: http://127.0.0.1:5000")
    app.run(debug=True, host='127.0.0.1', port=5000)