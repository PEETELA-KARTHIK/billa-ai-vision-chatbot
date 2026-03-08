from flask import Flask, request, render_template, session, url_for, flash, redirect
import os
import logging
import google.generativeai as genai
import PIL.Image
import secrets
from dotenv import load_dotenv

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Load environment variables from .env file if it exists
load_dotenv()

app = Flask(__name__)
# Use environment variable for secret key or generate a random one
app.secret_key = os.environ.get('SECRET_KEY', secrets.token_hex(16))

# Configure the Gemini API key from environment variable
API_KEY = os.environ.get('GEMINI_API_KEY')
if not API_KEY:
    logger.warning("GEMINI_API_KEY not set. Please create a .env file with your API key.")
else:
    genai.configure(api_key=API_KEY)

UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max upload size

# Ensure upload directory exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/', methods=['GET', 'POST'])
def upload_file():
    if request.method == 'POST':
        if 'image' in request.files:  # Image upload
            file = request.files['image']
            if file.filename == '':
                flash("No selected file", "error")
                return render_template('upload.html', error="No selected file")
            
            filename = secrets.token_hex(8) + os.path.splitext(file.filename)[1]
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            
            # Validate file type
            if not file.content_type.startswith('image/'):
                flash("Uploaded file is not an image.", "error")
                return render_template('upload.html', error="Uploaded file is not an image.")
            
            try:
                # Save file
                file.save(file_path)
                session['image_path'] = filename  # Store filename in session

                # Attempt to open image to check if it's valid
                img = PIL.Image.open(file_path)
                
                try:
                    # Use Gemini 1.5 Flash model for image analysis
                    model = genai.GenerativeModel(model_name="gemini-1.5-flash")
                    response = model.generate_content(["What is in this photo? Describe it in detail.", img])
                    result_text = response.text
                    
                    session['description'] = result_text  # Store description in session
                except Exception as api_error:
                    # If API call fails, provide a fallback message
                    logger.error(f"API Error: {str(api_error)}")
                    session['description'] = "I couldn't analyze this image. Please try again with a different image."
                
                return render_template('upload.html', result=session['description'], image_path=filename)
            except Exception as general_error:
                # Handle other exceptions
                try:
                    if os.path.exists(file_path):
                        os.remove(file_path)  # Remove file if there was an error
                except Exception:
                    pass
                flash(f"An error occurred: {str(general_error)}", "error")
                return render_template('upload.html', error=f"An error occurred: {str(general_error)}")
        
        elif 'question' in request.form:  # Question about the image
            question = request.form['question']
            if 'image_path' not in session:
                flash("No image uploaded", "error")
                return render_template('upload.html', error="No image uploaded")
            
            try:
                # Retrieve the saved image path
                img_path = os.path.join(app.config['UPLOAD_FOLDER'], session['image_path'])
                if not os.path.exists(img_path):
                    flash("Image not found. Please upload again.", "error")
                    return render_template('upload.html', error="Image not found. Please upload again.")
                
                img = PIL.Image.open(img_path)
                
                # Ask a question about the image
                try:
                    # Use Gemini 1.5 Flash model for answering questions about the image
                    model = genai.GenerativeModel(model_name="gemini-1.5-flash")
                    response = model.generate_content([question, img])
                    answer = response.text
                    
                    if not answer:
                        answer = "I couldn't analyze this image with your question. Please try again with a different question or image."
                except Exception as api_error:
                    # If API call fails, provide a fallback message
                    logger.error(f"API Error in question handling: {str(api_error)}")
                    answer = "I couldn't analyze this image with your question. Please try again with a different question or image."
                
                return render_template('upload.html', 
                                      result=session.get('description', ''), 
                                      question=question, 
                                      answer=answer, 
                                      image_path=session['image_path'])
            except Exception as general_error:
                flash(f"An error occurred: {str(general_error)}", "error")
                return render_template('upload.html', 
                                      result=session.get('description', ''), 
                                      error=f"An error occurred: {str(general_error)}", 
                                      image_path=session.get('image_path', None))
        
        elif 'chat_message' in request.form:  # General chat without image
            chat_message = request.form['chat_message']
            
            try:
                # Use Gemini 1.5 Flash model for general chat
                model = genai.GenerativeModel(model_name="gemini-1.5-flash")
                response = model.generate_content(chat_message)
                chat_response = response.text
                
                if not chat_response:
                    chat_response = "I couldn't process your message. Please try again with a different question."
            except Exception as api_error:
                # If API call fails, provide a fallback message
                logger.error(f"API Error in chat handling: {str(api_error)}")
                chat_response = "I couldn't process your message. Please try again with a different question."
            
            # Return the chat response along with any existing image data
            return render_template('upload.html', 
                                  result=session.get('description', ''), 
                                  chat_message=chat_message,
                                  chat_response=chat_response,
                                  image_path=session.get('image_path', None))

    # Initial page load
    greeting = "Hi, I am Billa. How can I assist you today?"
    return render_template('upload.html', greeting=greeting, result=None, image_path=None)

@app.errorhandler(413)
def too_large(e):
    flash("File is too large. Maximum size is 16MB.", "error")
    return render_template('upload.html', error="File is too large. Maximum size is 16MB."), 413

@app.errorhandler(500)
def server_error(e):
    flash("An internal server error occurred. Please try again later.", "error")
    return render_template('upload.html', error="An internal server error occurred. Please try again later."), 500

if __name__ == "__main__":
    if not os.path.exists(UPLOAD_FOLDER):
        os.makedirs(UPLOAD_FOLDER)
    app.run(port=5001, debug=True)
