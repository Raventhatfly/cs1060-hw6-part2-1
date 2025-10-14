# VOCA AI - Intelligent Organizational Command Center

VOCA AI is a comprehensive platform that empowers organizations through intelligent culture alignment, talent orchestration, and strategic decision-making. The platform provides tailored dashboards for executives, managers, and employees.

## 🚀 Features

### Executive Dashboard (Fully Implemented)
The executive dashboard serves as a command center to steer company direction while keeping culture strong:

- **Org Knowledge Base**: High-level synthesis of all team dashboards with visibility into knowledge cascade
- **Culture Alignment**: AI-powered diagnostics showing mission, vision, and values embodiment
- **Decision Readiness**: Real-time organizational intelligence via AI for strategic decisions
- **Leadership Impact**: Insights into how communication and decisions ripple through the company
- **Succession & Risk Signals**: Early detection of talent misfits, cultural drift, and bottlenecks

### Manager Dashboard (Placeholder)
Coming soon: Tools to orchestrate talent and ensure team alignment with organizational goals.

### Employee Dashboard (Placeholder)
Coming soon: Personal growth center and contribution tracking platform.

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

## 🛠️ Installation

1. Clone or navigate to the project directory:
```bash
cd e:\Harvard\Fall2025\CS1060\Homework\HW6\hw6_1
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## ▶️ Running the Application

1. Start the Flask server:
```bash
python app.py
```

2. Open your web browser and navigate to:
```
http://localhost:5000
```

3. The application will be running on port 5000 by default.

## 📁 Project Structure

```
hw6_1/
├── app.py                          # Flask application & API endpoints
├── requirements.txt                # Python dependencies
├── templates/
│   ├── base.html                  # Base template with navigation
│   ├── index.html                 # Landing page with dashboard selection
│   ├── executive_dashboard.html   # Fully implemented executive dashboard
│   ├── manager_dashboard.html     # Placeholder for manager features
│   └── employee_dashboard.html    # Placeholder for employee features
└── README.md                      # This file
```

## 🎯 Usage Guide

### Navigating Dashboards

1. **Landing Page**: Select your role (Executive, Manager, or Employee)
2. **Executive Dashboard**: View real-time organizational insights across 5 key areas
3. **Manager/Employee Dashboards**: Preview upcoming features

### Executive Dashboard Features

#### Quick Stats
- Culture Score with trend indicator
- Decision Readiness score
- Leadership Impact metrics
- Risk Level assessment

#### Org Knowledge Base
- Team and employee counts
- Knowledge article metrics
- Knowledge flow visualization (top-down, bottom-up, cross-team)
- Recent knowledge updates with impact levels

#### Culture Alignment
- Overall alignment score with visual progress bar
- Mission, Vision, and Values breakdowns
- Department-level alignment with trends
- AI-generated key insights

#### Decision Readiness
- Active decision tracking
- AI recommendations with confidence scores
- Data point and stakeholder counts
- Decision status indicators

#### Leadership Impact
- Communication reach and clarity metrics
- Recent communication tracking with engagement scores
- Decision impact analysis with velocity changes
- Sentiment analysis

#### Succession & Risk Signals
- Active risk signals with severity levels
- Detailed recommendations for each risk
- Succession readiness by leadership level
- Organizational bottleneck identification

### API Endpoints

The application provides RESTful API endpoints for each executive dashboard feature:

- `GET /api/executive/org-knowledge` - Organizational knowledge data
- `GET /api/executive/culture-alignment` - Culture alignment metrics
- `GET /api/executive/decision-readiness` - Decision intelligence data
- `GET /api/executive/leadership-impact` - Leadership impact metrics
- `GET /api/executive/succession-risk` - Risk signals and succession data

## 🎨 Design Features

- **Modern UI**: Built with Tailwind CSS for a clean, professional look
- **Responsive Design**: Works seamlessly on desktop and mobile devices
- **Real-time Updates**: Dashboard refreshes every 30 seconds
- **Animated Progress Bars**: Smooth transitions for visual appeal
- **Color-coded Metrics**: Intuitive color system for quick insights
- **Font Awesome Icons**: Professional iconography throughout

## 🔄 Data Refresh

The executive dashboard automatically refreshes data every 30 seconds to provide real-time insights. You can also manually refresh by reloading the page.

## 🚦 Status Indicators

- **Green**: Positive trends, high performance, low risk
- **Yellow/Orange**: Caution, moderate risk, needs attention
- **Red**: Critical issues, high risk, immediate action required
- **Purple/Blue**: Neutral metrics, informational data

## 🔐 Security Notes

This is a demo application with simulated data. For production use:
- Implement proper authentication and authorization
- Use environment variables for sensitive configuration
- Add HTTPS/SSL encryption
- Implement database for persistent data storage
- Add input validation and sanitization
- Implement rate limiting and CSRF protection

## 📊 Sample Data

The application currently uses generated sample data to demonstrate functionality. In production, this would connect to:
- HR systems for employee data
- Performance management platforms
- Communication tools (Slack, email)
- Survey and feedback systems
- Learning management systems

## 🤝 Contributing

This is an academic project for CS1060 at Harvard. For questions or feedback, please contact the development team.

## 📝 License

This project is created for educational purposes as part of CS1060 coursework.

## 🎓 Academic Context

**Course**: CS1060 - Fall 2025  
**Assignment**: HW6  
**Institution**: Harvard University

---

**Built with ❤️ using Flask, Tailwind CSS, and AI-powered insights**
