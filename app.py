import os
import boto3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# --- CONFIGURATION ---
# Replace with your actual S3 bucket name created in Part 1
S3_BUCKET = "cc-group2-image-upload-bucket-02"
# Ensure your EC2 has an IAM Role attached so you don't need Access Keys here
s3_client = boto3.client('s3')

@app.route('/')
def index():
    # Renders your uploaded index.html
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'image' not in request.files:
        return "No file part in the request", 400
    
    file = request.files['image']
    
    if file.filename == '':
        return "No file selected", 400

    try:
        # Upload the file to S3
        # The IAM role on your EC2 provides the permission for this call
        s3_client.upload_fileobj(
            file,
            S3_BUCKET,
            file.filename,
            ExtraArgs={'ContentType': file.content_type}
        )
        # On success, show your success.html
        return render_template('success.html')
        
    except Exception as e:
        return f"Error uploading to S3: {str(e)}", 500

if __name__ == '__main__':
    # Run on port 80 as required by the assignment
    app.run(host='0.0.0.0', port=80)