from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
import os
from datetime import datetime
import json
import markdown
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Configure Gemini API
genai.configure(api_key=os.getenv('GEMINI_API_KEY'))

# Initialize the model
model = genai.GenerativeModel('gemini-2.0-flash-exp')

def get_ai_analysis(symbol):
    print(f"Getting AI analysis for {symbol}")
    """Get comprehensive AI analysis for the stock symbol"""
    try:
        analysis_prompt = f"""
        Provide a comprehensive fundamental and technical analysis for the stock symbol: {symbol}
        
        Please analyze the following aspects and format your response using markdown:
        
        ## 1. COMPANY OVERVIEW
        - Business model and core operations
        - Industry position and competitive advantages
        - Recent business developments and strategic initiatives
        
        ## 2. FUNDAMENTAL ANALYSIS
        - Financial health assessment
        - Revenue growth trends and profitability
        - Debt levels and financial stability
        - Management quality and corporate governance
        - Market position and competitive moat
        
        ## 3. TECHNICAL ANALYSIS
        - Current price trends and momentum
        - Support and resistance levels
        - Volume analysis and market sentiment
        - Technical indicators and chart patterns
        - Short-term and long-term outlook
        
        ## 4. INDUSTRY & MARKET ANALYSIS
        - Industry trends and growth prospects
        - Market conditions and economic factors
        - Regulatory environment and risks
        - Competitive landscape analysis
        
        ## 5. RECENT NEWS & EVENTS
        - Latest company news and announcements
        - Earnings reports and guidance
        - Analyst upgrades/downgrades
        - Market-moving events and catalysts
        
        ## 6. INVESTMENT RECOMMENDATION
        - **Buy/Hold/Sell** recommendation with clear reasoning
        - Price target and time horizon
        - Risk factors and key concerns
        - Portfolio allocation suggestions
        
        ## 7. RISK ASSESSMENT
        - Key risks and potential challenges
        - Market volatility considerations
        - Sector-specific risks
        - Mitigation strategies
        
        Please provide specific, actionable insights and use current market knowledge. 
        Use markdown formatting with headers, bullet points, **bold text**, and tables where appropriate.
        """
        
        response = model.generate_content(analysis_prompt)
        print("Response:",response)
        print(response.text)
        return response.text
    except Exception as e:
        print(f"Error with AI analysis: {e}")
        return f"Error generating analysis: {str(e)}"


@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze_stock():
    try:
        data = request.get_json()
        symbol = data.get('symbol', '').upper()
        
        if not symbol:
            return jsonify({'error': 'Stock symbol is required'}), 400
        
        # Get AI analysis
        analysis = get_ai_analysis(symbol)
        
        # Convert markdown to HTML
        html_analysis = markdown.markdown(analysis, extensions=['tables', 'fenced_code', 'toc'])
        
        return jsonify({
            'symbol': symbol,
            'analysis': html_analysis,
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health')
def health():
    return jsonify({'status': 'healthy'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
