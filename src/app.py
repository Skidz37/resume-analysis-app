from flask import Flask, request, jsonify
from resume_parser import parse_resume
from analysis import rate_resume
from suggestions import generate_suggestions
from summary_generator import generate_summary

app = Flask(__name__)

@app.route('/upload', methods=['POST'])
def upload_resume():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    
    # Parse the resume
    parsed_data = parse_resume(file)
    
    # Rate the resume
    rating, suggestions = rate_resume(parsed_data)
    
    # Generate summary
    summary = generate_summary(parsed_data)
    
    return jsonify({
        'parsed_data': parsed_data,
        'rating': rating,
        'suggestions': suggestions,
        'summary': summary
    })

if __name__ == '__main__':
    app.run(debug=True)