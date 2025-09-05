# AI Stock Analysis

A modern web application for comprehensive stock analysis powered entirely by Google's Gemini Flash 2.5 AI model. The app provides detailed fundamental and technical analysis, investment recommendations, and market insights using only AI intelligence.

## Features

- 🤖 **Pure AI Analysis**: Uses only Gemini Flash 2.5 for comprehensive analysis
- 📊 **Fundamental Analysis**: Financial health, growth trends, and profitability
- 📈 **Technical Analysis**: Price trends, support/resistance, and technical indicators
- 🏢 **Company Overview**: Business model, competitive advantages, and strategy
- 📰 **News & Events**: Recent developments and market-moving events
- 💡 **Investment Recommendations**: AI-generated Buy/Hold/Sell with reasoning
- ⚠️ **Risk Assessment**: Comprehensive risk analysis and mitigation strategies
- 📱 **Responsive Design**: Modern, mobile-friendly interface
- ⚡ **Fast Performance**: Optimized for quick AI-powered analysis

## Tech Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **AI Model**: Google Gemini Flash 2.5
- **Data Source**: AI-powered analysis (no external data APIs)
- **Styling**: Custom CSS with modern design principles

## Setup Instructions

### 1. Clone and Install Dependencies

```bash
# Install Python dependencies
pip3 install -r requirements.txt
```

### 2. Get API Keys

#### Gemini API Key
1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Create a new API key
3. Copy the key for environment setup

#### AI-Powered Analysis
- **No external data APIs required!** The app uses only Gemini Flash 2.5 for all analysis

### 3. Environment Setup

Create a `.env` file in the project root:

```bash
# Gemini API Key
GEMINI_API_KEY=your_gemini_api_key_here

# Note: Only Gemini API key is required - no external data APIs needed
```

### 4. Run the Application

```bash
python3 app.py
# or
python3 run.py
```

The application will be available at `http://localhost:5000`

## Usage

1. **Enter Stock Symbol**: Type any valid stock symbol (e.g., AAPL, MSFT, GOOGL)
2. **Click Analyze**: The AI will provide comprehensive analysis
3. **Review Results**: 
   - Company overview and business model
   - Fundamental analysis (financial health, growth trends)
   - Technical analysis (price trends, indicators)
   - Industry and market analysis
   - Recent news and events
   - Investment recommendation with reasoning
   - Risk assessment and mitigation strategies

## API Endpoints

- `GET /` - Main application interface
- `POST /analyze` - Analyze a stock symbol
- `GET /health` - Health check endpoint

## Example Analysis

The AI provides comprehensive analysis including:
- **Company Overview**: Business model, competitive advantages, strategic initiatives
- **Fundamental Analysis**: Financial health, revenue trends, profitability, debt levels
- **Technical Analysis**: Price trends, support/resistance, volume analysis, indicators
- **Industry Analysis**: Market trends, competitive landscape, regulatory environment
- **News & Events**: Recent developments, earnings reports, analyst actions
- **Investment Recommendation**: Buy/Hold/Sell with clear reasoning and price targets
- **Risk Assessment**: Key risks, volatility considerations, mitigation strategies

## Project Structure

```
assignment/
├── app.py                 # Flask backend application
├── requirements.txt       # Python dependencies
├── README.md             # This file
└── templates/
    └── index.html        # Frontend HTML template
```

## Dependencies

- **Flask**: Web framework
- **google-generativeai**: Gemini AI integration
- **No external data dependencies**: Pure AI-powered analysis
- **python-dotenv**: Environment variable management

## Notes

- The app uses only Gemini Flash 2.5 for all analysis
- No external data APIs or rate limits
- All analysis is generated in real-time using AI
- No data is stored permanently
- Pure AI-powered insights and recommendations

## Troubleshooting

1. **API Key Issues**: Ensure Gemini API key is correctly set in `.env`
2. **Invalid Symbols**: Use standard stock symbols (e.g., AAPL not Apple Inc.)
3. **Network Issues**: Check internet connection for AI analysis
4. **AI Analysis Issues**: If analysis fails, try a different stock symbol

## License

This project is for educational purposes. Please respect API terms of service.
