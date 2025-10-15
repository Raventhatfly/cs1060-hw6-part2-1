from flask import Flask, render_template, jsonify
from datetime import datetime, timedelta
import random

app = Flask(__name__)
app.config['SECRET_KEY'] = 'voca-ai-secret-key-2025'

# Sample data generators for the executive dashboard
def generate_org_knowledge_data():
    """Generate organizational knowledge base data"""
    return {
        'total_teams': 12,
        'total_employees': 247,
        'knowledge_articles': 1842,
        'recent_updates': [
            {'team': 'Engineering', 'topic': 'API Architecture', 'timestamp': '2h ago', 'impact': 'high'},
            {'team': 'Product', 'topic': 'Q1 Roadmap', 'timestamp': '5h ago', 'impact': 'critical'},
            {'team': 'Sales', 'topic': 'Enterprise Strategy', 'timestamp': '1d ago', 'impact': 'medium'},
            {'team': 'Marketing', 'topic': 'Brand Guidelines', 'timestamp': '2d ago', 'impact': 'medium'},
        ],
        'knowledge_flow': {
            'top_down': 68,
            'bottom_up': 82,
            'cross_team': 54
        }
    }

def generate_culture_alignment_data():
    """Generate culture alignment metrics"""
    return {
        'overall_score': 87,
        'mission_alignment': 92,
        'vision_alignment': 85,
        'values_alignment': 84,
        'by_department': [
            {'name': 'Engineering', 'score': 89, 'trend': 'up'},
            {'name': 'Product', 'score': 91, 'trend': 'up'},
            {'name': 'Sales', 'score': 85, 'trend': 'stable'},
            {'name': 'Marketing', 'score': 88, 'trend': 'up'},
            {'name': 'Customer Success', 'score': 93, 'trend': 'up'},
            {'name': 'Operations', 'score': 81, 'trend': 'down'},
        ],
        'key_insights': [
            'Engineering team showing strong cultural adoption of innovation value',
            'Operations team needs attention - misalignment on collaboration practices',
            'Customer Success exemplifies mission-first mindset',
        ]
    }

def generate_decision_readiness_data():
    """Generate decision readiness intelligence"""
    return {
        'active_decisions': 8,
        'pending_input': 3,
        'recent_decisions': [
            {
                'title': 'Market Expansion to APAC',
                'status': 'analysis',
                'ai_recommendation': 'Proceed with caution',
                'confidence': 78,
                'data_points': 142,
                'stakeholders': 15
            },
            {
                'title': 'Product Line Extension',
                'status': 'ready',
                'ai_recommendation': 'Strongly recommend',
                'confidence': 92,
                'data_points': 284,
                'stakeholders': 23
            },
            {
                'title': 'Organizational Restructuring',
                'status': 'needs_data',
                'ai_recommendation': 'Insufficient data',
                'confidence': 45,
                'data_points': 67,
                'stakeholders': 8
            },
        ],
        'collective_intelligence_score': 85
    }

def generate_leadership_impact_data():
    """Generate leadership impact metrics"""
    return {
        'communication_reach': 94,
        'message_clarity': 88,
        'action_alignment': 91,
        'recent_communications': [
            {
                'type': 'All-Hands',
                'date': '3 days ago',
                'reach': 247,
                'engagement': 89,
                'sentiment': 'positive',
                'ripple_effect': 'High adoption of new strategic priorities'
            },
            {
                'type': 'Leadership Update',
                'date': '1 week ago',
                'reach': 35,
                'engagement': 94,
                'sentiment': 'very positive',
                'ripple_effect': 'Managers aligned on Q2 objectives'
            },
        ],
        'decision_impact': [
            {'decision': 'Remote work policy', 'affected_teams': 12, 'sentiment': 95, 'velocity_change': '+12%'},
            {'decision': 'New hiring targets', 'affected_teams': 8, 'sentiment': 78, 'velocity_change': '+8%'},
        ]
    }

def generate_succession_risk_data():
    """Generate succession planning and risk signals"""
    return {
        'risk_level': 'medium',
        'talent_risks': [
            {
                'type': 'High performer disengagement',
                'severity': 'high',
                'affected': 'Sarah Chen - VP Engineering',
                'signals': ['Reduced meeting participation', 'External recruiter contact detected'],
                'recommendation': 'Schedule 1-on-1 within 48 hours'
            },
            {
                'type': 'Cultural drift',
                'severity': 'medium',
                'affected': 'Operations Team',
                'signals': ['Declining values survey scores', 'Increased siloed behavior'],
                'recommendation': 'Team culture intervention recommended'
            },
            {
                'type': 'Succession gap',
                'severity': 'medium',
                'affected': 'Product Leadership',
                'signals': ['No clear successor for CPO', 'Limited senior IC progression'],
                'recommendation': 'Accelerate leadership development program'
            },
        ],
        'succession_readiness': {
            'C-level': 67,
            'VP-level': 82,
            'Director-level': 91
        },
        'bottlenecks': [
            {'area': 'Technical Architecture Decisions', 'impact': 'high', 'owner': 'CTO'},
            {'area': 'Product Prioritization', 'impact': 'medium', 'owner': 'CPO'},
        ]
    }

# Routes
@app.route('/')
def index():
    """Landing page with dashboard selection"""
    return render_template('index.html')

@app.route('/executive')
def executive_dashboard():
    """Executive dashboard view"""
    return render_template('executive_dashboard.html')

@app.route('/manager')
def manager_dashboard():
    """Manager dashboard placeholder"""
    return render_template('manager_dashboard.html')

@app.route('/employee')
def employee_dashboard():
    """Employee dashboard placeholder"""
    return render_template('employee_dashboard.html')

# API endpoints for executive dashboard
@app.route('/api/executive/org-knowledge')
def api_org_knowledge():
    return jsonify(generate_org_knowledge_data())

@app.route('/api/executive/culture-alignment')
def api_culture_alignment():
    return jsonify(generate_culture_alignment_data())

@app.route('/api/executive/decision-readiness')
def api_decision_readiness():
    return jsonify(generate_decision_readiness_data())

@app.route('/api/executive/leadership-impact')
def api_leadership_impact():
    return jsonify(generate_leadership_impact_data())

@app.route('/api/executive/succession-risk')
def api_succession_risk():
    return jsonify(generate_succession_risk_data())

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

# Export the app for Vercel
application = app
