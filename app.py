"""
Flask application for AI Email Reply Generator
Main server file with routes and endpoints
"""

from flask import Flask, render_template, request, jsonify
from ai_service import generate_reply, generate_multiple_replies
from database import init_db, save_reply, get_reply_history
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key')

# Initialize database
init_db()


@app.route('/')
def index():
    """Render the main page"""
    return render_template('index.html')


@app.route('/generate', methods=['POST'])
def generate():
    """
    Generate AI email reply
    Expects JSON: {email_text, tone, length}
    Returns JSON: {success, reply, error}
    """
    try:
        data = request.get_json()
        
        email_text = data.get('email_text', '').strip()
        language = data.get('language', 'English')
        tone = data.get('tone', 'Professional')
        length = data.get('length', 'Medium')
        count = int(data.get('count', 3))
        
        # Validate input
        if not email_text:
            return jsonify({
                'success': False,
                'error': 'Email text is required'
            }), 400
        
        # Generate multiple reply variations using AI
        try:
            replies = generate_multiple_replies(email_text, tone, length, language, count)
            
            if not replies:
                return jsonify({
                    'success': False,
                    'error': 'Failed to generate any replies'
                }), 500
                
        except Exception as ai_error:
            print(f"AI Error: {str(ai_error)}")  # Debug log
            return jsonify({
                'success': False,
                'error': f'AI generation failed: {str(ai_error)}'
            }), 500
        
        # Save all replies to database
        try:
            for reply in replies:
                save_reply(email_text, tone, length, reply)
        except Exception as db_error:
            print(f"Database Error: {str(db_error)}")  # Debug log
            # Continue even if database save fails
        
        return jsonify({
            'success': True,
            'replies': replies,
            'count': len(replies)
        })
        
    except Exception as e:
        print(f"General Error: {str(e)}")  # Debug log
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/history')
def history():
    """Render the history page with previous replies"""
    replies = get_reply_history()
    return render_template('history.html', replies=replies)


@app.route('/api/history')
def api_history():
    """API endpoint to get reply history as JSON"""
    try:
        replies = get_reply_history()
        return jsonify({
            'success': True,
            'replies': replies
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
