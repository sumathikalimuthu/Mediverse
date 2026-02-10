# import os
# from pydub import AudioSegment
# from subprocess import Popen, PIPE
# from fastapi import Depends, FastAPI, UploadFile, File,Request,File,Form,HTTPException
# from fastapi.responses import JSONResponse
# from fastapi.templating import Jinja2Templates
# from fastapi.staticfiles import StaticFiles
# import uvicorn
# from werkzeug.utils import secure_filename
# # import ollama
# from faster_whisper import WhisperModel
# import subprocess
# import os
# import requests
# import platform
# from tqdm import tqdm
# from pydub.utils import which
# from user_management.middleware import router as user_router, global_auth_dependency, oauth2_scheme
# from user_management.restricted_routes import UserAuthMiddleware
# from user_management.users import  router as user_routes
# from user_management.models import get_current_user ,UserPrompts
# from user_management.utils import User
# from sqlalchemy.orm import Session
# from medical_templates.models import Template
# from fastapi.middleware.cors import CORSMiddleware
# from user_management.models import get_db


# def check_and_install_ffmpeg():
#     try:
#         # Check ffmpeg installation
#         subprocess.run(["ffmpeg", "-version"], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
#         print("ffmpeg is already installed on your system.")
#     except FileNotFoundError:
#         print("ffmpeg is not installed. Attempting to install it...")
#         try:
#             subprocess.run(["sudo", "apt", "update"], check=True)
#             subprocess.run(["sudo", "apt", "install", "-y", "ffmpeg"], check=True)
#             print("ffmpeg has been installed successfully!")
#         except Exception as e:
#             print(f"An error occurred while installing ffmpeg: {e}")
#             return False
    
#     # Verify and set ffmpeg path for pydub
#     ffmpeg_path = which("ffmpeg")
#     ffprobe_path = which("ffprobe")
    
#     if not ffmpeg_path or not ffprobe_path:
#         print("Failed to locate ffmpeg or ffprobe for pydub.")
#         return False

#     AudioSegment.converter = ffmpeg_path
#     AudioSegment.ffprobe = ffprobe_path
#     print(f"ffmpeg path: {ffmpeg_path}")
#     return True

# # Ensure ffmpeg is installed and configured
# if not check_and_install_ffmpeg():
#     print("Failed to install or configure ffmpeg. Exiting...")
#     exit(1)

# def download_file(url, output_path):
#     """
#     Downloads a file from the given URL and saves it to the specified path.
#     Displays a progress bar in MB/s.
#     """
#     print(f"Downloading {url}...")
#     response = requests.get(url, stream=True)
#     response.raise_for_status()  

#     # Get the total file size in bytes
#     total_size = int(response.headers.get('content-length', 0))
#     block_size = 64000  # 64 KB chunks

#     # Initialize the progress bar
#     progress_bar = tqdm(total=total_size, unit='B', unit_scale=True, desc=output_path)

#     with open(output_path, 'wb') as file:
#         for chunk in response.iter_content(chunk_size=block_size):
#             if chunk:
#                 file.write(chunk)
#                 progress_bar.update(len(chunk))  # Update the progress bar

#     progress_bar.close()  # Close the progress bar
#     print(f"Downloaded {output_path} successfully.")

# def install_ollama():
#     try:
#         # Check if Ollama is installed
#         subprocess.run(["ollama", "--version"], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
#         print("✅ Ollama is already installed.")
#     except FileNotFoundError:
#         print("⚙️ Ollama is not installed. Installing Ollama...")

#         system = platform.system().lower()

#         if system == "windows":
#             try:
#                 # URL and path for the Ollama installer (Windows)
#                 installer_url = "https://ollama.ai/download/OllamaSetup.exe"
#                 installer_path = "OllamaSetup.exe"

#                 # Download the installer using requests
#                 download_file(installer_url, installer_path)

#                 # Run the installer silently
#                 subprocess.run([installer_path, "/S"], check=True)

#                 # Clean up the installer
#                 os.remove(installer_path)

#                 print("✅ Ollama installed successfully on Windows.")
#             except subprocess.CalledProcessError as e:
#                 print(f"❌ Failed to install Ollama on Windows: {e}")

#         elif system == "linux":
#             try:
#                 print("Detected Ubuntu/Linux - Installing Ollama using curl...")
#                 subprocess.run("curl -fsSL https://ollama.com/install.sh | sh", shell=True, check=True)
#                 print("✅ Ollama installed successfully on Ubuntu.")
#             except subprocess.CalledProcessError as e:
#                 print(f"❌ Failed to install Ollama on Ubuntu: {e}")

#         elif system == "darwin":  # macOS is 'Darwin'
#             try:
#                 print("Detected macOS - Installing Ollama using brew...")
#                 subprocess.run("brew install ollama", shell=True, check=True)
#                 print("✅ Ollama installed successfully on macOS.")
#             except subprocess.CalledProcessError as e:
#                 print(f"❌ Failed to install Ollama on macOS: {e}")
#                 print("⚠️ Make sure Homebrew is installed (https://brew.sh)")

#         else:
#             print(f"❌ Unsupported OS: {system}")
#             exit(1)

# # Call the function to install Ollama
# install_ollama()

# # Check if the llama3.2 model is already downloaded
# llama_model_name = "llama3.2"  # You can change this to "llama3" if you want the latest LLaMA 3
# print(f"🚀 Downloading {llama_model_name} using Ollama...")
# subprocess.run(["ollama", "pull", llama_model_name], check=True)



# app = FastAPI(dependencies=[Depends(global_auth_dependency)])

# # Uploads folder setup
# UPLOAD_FOLDER = "uploads"
# os.makedirs(UPLOAD_FOLDER, exist_ok=True)
# app.extra["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# # Template setup
# templates = Jinja2Templates(directory="templates")

# app.include_router(user_router) 

# app.include_router(user_routes, prefix="")

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["http://localhost:5173","http://127.0.0.1:5173"],  # Adjust to match your frontend's origin
#     allow_credentials=True,  # Allow cookies (for access_token, refresh_token)
#     allow_methods=["GET", "POST", "OPTIONS"],  # Explicitly allow POST and OPTIONS
#     allow_headers=["*"],  # Allow all headers (or specify ["Content-Type", "Authorization"])
# )

# # app.add_middleware(UserAuthMiddleware)

# # Mount the static folder
# app.mount("/static", StaticFiles(directory="static"), name="static")

# # Path to custom model directory (inside your project folder)
# CUSTOM_MODEL_DIR = os.path.abspath("whisper-models")

# # Allowed video and audio formats
# ALLOWED_EXTENSIONS = {'mp4', 'avi', 'mov', 'mkv', 'wmv', 'flv', 'webm', 'mpeg', 'mpg', '3gp', 'ogv', 
#                       'wav', 'flac', 'ogg', 'aac', 'm4a'}

# def allowed_file(filename):
#     return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# # def convert_to_mp3(input_path, output_path):
# #     try:
# #         file_extension = input_path.rsplit('.', 1)[1].lower()  # Get file extension

# #         # Use FFmpeg to extract audio for video files
# #         if file_extension in {'mp4', 'avi', 'mov', 'mkv', 'wmv', 'flv', 'webm', 'mpeg', 'mpg', '3gp', 'ogv'}:
# #             temp_audio = input_path.rsplit('.', 1)[0] + "_audio.wav"  # Temporary WAV file

# #             # Extract audio using FFmpeg
# #             subprocess.run(["ffmpeg", "-i", input_path, "-q:a", "0", "-map", "a", temp_audio, "-y"], check=True)

# #             # Convert to MP3 using pydub
# #             audio = AudioSegment.from_file(temp_audio, format="wav")
# #             audio.export(output_path, format="mp3")

# #             print(f"Temporary WAV file kept at: {temp_audio}")

# #         else:
# #             # Direct conversion for audio files
# #             audio = AudioSegment.from_file(input_path, format=file_extension)
# #             audio.export(output_path, format="mp3")

# #         return f"Conversion successful: {output_path}"
    
# #     except Exception as e:
# #         raise RuntimeError(f"Error converting {file_extension.upper()} to MP3: {e}")
# def convert_to_mp3(input_path, output_path):
#     try:
#         file_extension = input_path.rsplit('.', 1)[1].lower() 
#         temp_audio = input_path.rsplit('.', 1)[0] + "_audio.wav"  

#         probe = subprocess.run(["ffmpeg", "-i", input_path], stderr=subprocess.PIPE, text=True)
#         if "Audio:" not in probe.stderr:
#             raise RuntimeError(f"Error: No audio stream found in {input_path}")

#         subprocess.run(["ffmpeg", "-i", input_path, "-vn", "-acodec", "pcm_s16le", temp_audio, "-y"], check=True)

#         audio = AudioSegment.from_file(temp_audio, format="wav")
#         audio.export(output_path, format="mp3")

#         print(f"Temporary WAV file kept at: {temp_audio}")
#         return f"Conversion successful: {output_path}"
    
#     except Exception as e:
#         raise RuntimeError(f"Error converting {file_extension.upper()} to MP3: {e}")

# #ollama api method for summarize
# # def llama_to_summarize(text, model="llama3.2"):
# #     """Summarize the given text to approximately 60% of its length using Ollama API."""
# #     json_prompt = f"Summarize the following text to approximately 60% of its length:\n\n{text}"

# #     try:
# #         response = ollama.chat(model=model, messages=[{"role": "user", "content": json_prompt}])
# #         return response['message']['content']
# #     except Exception as e:
# #         return f"Unexpected error: {str(e)}"

# #summarization function subprocess
# def llama_to_summarize(text, model="llama3.2"):
#     json_prompt = f"Summarize the following text to approximately 60% of its length:\n\n{text}"
#     try:
#         process = Popen(['ollama', 'run', model], stdin=PIPE, stdout=PIPE, stderr=PIPE, text=True, encoding='utf-8')
#         stdout, stderr = process.communicate(input=json_prompt)
#         if process.returncode != 0:
#             raise RuntimeError(f"Error: {stderr.strip()}")
#         return stdout.strip()
    
#     except Exception as e:
#         return f"Unexpected error: {str(e)}"


# #summarization function subprocess
# def llama_to_soapnote(text, model="llama3.2"):
#     json_prompt = f"Generate SOAP Notes for this context (Subjective,Objective,Assessment,Plan):\n\n{text}"
#     try:
#         process = Popen(['ollama', 'run', model], stdin=PIPE, stdout=PIPE, stderr=PIPE, text=True, encoding='utf-8')
#         stdout, stderr = process.communicate(input=json_prompt)
#         if process.returncode != 0:
#             raise RuntimeError(f"Error: {stderr.strip()}")
#         return stdout.strip()
    
#     except Exception as e:
#         return f"Unexpected error: {str(e)}"
    
# #ollama api method for template
# # def llama_query(user_prompt, context, model="llama3.2"):
# #     """Generate a response using the Ollama Python API."""
# #     combined_prompt = (
# #         " Follow - up Instructions : Only include details explicitly provided in the  context  and  (Do not provide the Patient Information)\n\n"
# #         f"User Instructions:\n\n{user_prompt}\n\n"
# #         f"Context:\n{context}\n\n"
# #     )

# #     try:
# #         response = ollama.chat(model=model, messages=[{"role": "user", "content": combined_prompt}])
# #         return response['message']['content']
# #     except Exception as e:
# #         return f"Unexpected error: {str(e)}"

# #subprocess for template
# def llama_query(user_prompt, context, model="llama3.2"):
#     combined_prompt = (
#         f" Follow-up  Instructions: Only  include  details  explicitly  provided  in  the  context  and (Do not provide the Patient Information)\n\n\n"
#         f"User Instructions:\n\n{user_prompt}\n\n"
#         f"Context:\n{context}\n\n"
#     )
#     try:
#         process = Popen(['ollama', 'run', model], stdin=PIPE, stdout=PIPE, stderr=PIPE, text=True, encoding='utf-8')
#         stdout, stderr = process.communicate(input=combined_prompt)
#         if process.returncode != 0:
#             raise RuntimeError(f"Error: {stderr.strip()}")
#         return stdout.strip()

#     except Exception as e:
#         return f"Unexpected error: {str(e)}"

# #ollama api method
# # def llama_combine(context, model="llama3.2"):
# #     """Generate a response using the Ollama Python API."""
# #     combined_prompt = f"Combine the following template:\n{context}\n\n"

# #     try:
# #         response = ollama.chat(model=model, messages=[{"role": "user", "content": combined_prompt}])
# #         return response['message']['content']
# #     except Exception as e:
# #         return f"Unexpected error: {str(e)}"

# #subprocess method for combining
# def llama_combine(context, model="llama3.2"):
#     combined_prompt = (
#         f"combine the following template :\n{context}\n\n"
#     )
#     try:
#         process = Popen(['ollama', 'run', model], stdin=PIPE, stdout=PIPE, stderr=PIPE, text=True, encoding='utf-8')
#         stdout, stderr = process.communicate(input=combined_prompt)
#         if process.returncode != 0:
#             raise RuntimeError(f"Error: {stderr.strip()}")
#         return stdout.strip()

#     except Exception as e:
#         return f"Unexpected error: {str(e)}"


# def chunk_text(text, max_words):
#     words = text.split()
#     return [' '.join(words[i:i + max_words]) for i in range(0, len(words), max_words)]


# def generate_template_with_chunks(template_text, summarized_text, model="llama3.2", max_words=350):
#     # Check if template exceeds the max word count
#     if len(template_text.split()) <= max_words:
#         print("Normal method is activated")
#         user_prompt = template_text
#         context = summarized_text
#         # If the template is small enough, process it as a whole
#         return llama_query(user_prompt, context, model)
    
#     # Chunk the template text if it exceeds max_words
#     print("chunk method is activated...")
#     chunks = chunk_text(template_text, max_words)
#     combined_results = []

#     # Process each chunk of the template along with the summarized text
#     for chunk in chunks:
#         # For each chunk, pass summarized text as the context and the current chunk as the user prompt
#         user_prompt = chunk  # Current chunk is the user prompt
#         input_to_model = summarized_text  # Summarized text as context

#         # Pass the current chunk (user prompt) and summarized text (context) to the model
#         chunk_result = llama_query(user_prompt, input_to_model, model)
#         combined_results.append(chunk_result)  # Collect the result from each chunk

#     # Combine all chunk results for final processing
#     final_result = llama_combine("\n\n".join(combined_results).strip(), model)  # Final result without user prompt
#     return final_result

# #ollama api method for json
# # def llama_convert_to_json(template_output, model="llama3.2"):
# #     """Convert the given template into JSON format using Ollama API."""
# #     json_prompt = f"Convert the following template into JSON format:\n\n{template_output}"

# #     try:
# #         response = ollama.chat(model=model, messages=[{"role": "user", "content": json_prompt}])
# #         return response['message']['content']
# #     except Exception as e:
# #         return f"Unexpected error: {str(e)}"

# #subprocess method for json
# def llama_convert_to_json(template_output, model="llama3.2"):
#     json_prompt = f"Convert the following template into JSON format:\n\n{template_output}"
#     try:
#         process = Popen(['ollama', 'run', model], stdin=PIPE, stdout=PIPE, stderr=PIPE, text=True, encoding='utf-8')
#         stdout, stderr = process.communicate(input=json_prompt)
#         if process.returncode != 0:
#             raise RuntimeError(f"Error: {stderr.strip()}")
#         return stdout.strip()
#     except Exception as e:
#         return f"Unexpected error: {str(e)}"

# def load_whisper(model_size="small"):

#     print(f"Loading Whisper model '{model_size}' from: {CUSTOM_MODEL_DIR}")

#     # This will automatically download to `whisper-models` if needed
#     model = WhisperModel(model_size, download_root=CUSTOM_MODEL_DIR)

#     print(f"Whisper '{model_size}' model loaded successfully.")
#     return model

# def transcribe_audio(mp4_path):
#     try:
#         print(f"Processing MP4 file: {mp4_path}")
#         model = load_whisper()  # Load the whisper model 
#         print("Whisper model loaded successfully.")
        
#         # Define the path to the Music folder
#         music_folder = os.path.join(os.getcwd(), "audio files")
        
#         # Check if the Music folder exists, if not, create it
#         os.makedirs(music_folder, exist_ok=True)
#         print(f"Music folder created/exists at: {music_folder}")
        
#         # Define the MP3 path inside the Music folder
#         mp3_path = os.path.join(music_folder, "output_audio.mp3")
        
#         convert_to_mp3(mp4_path, mp3_path)
#         print(f"MP4 file converted to MP3 at: {mp3_path}")
        
#         # Transcribe the file
#         segments, info = model.transcribe(mp3_path)
        
#         # Combine all segments into one string (full transcription)
#         transcription_text = " ".join(segment.text for segment in segments)
        
#         print(f"Transcription result: {transcription_text}")
#         return transcription_text

#     except Exception as e:
#         print(f"Error during transcription: {e}")
#         return f"Error during transcription: {e}"


# def process_data(data, user_prompt):
#     summarized_text = llama_to_summarize(data)
#     print(summarized_text)
#     soap_note = llama_to_soapnote(data)
#     print(soap_note)
#     template_output = generate_template_with_chunks(user_prompt,summarized_text)
#     print("combined template : ", template_output)
#     json_output = llama_convert_to_json(template_output)
#     print(json_output)
#     return  soap_note,template_output, json_output#, json_output,soap_note

# @app.get("/")
# async def home(request: Request):
#     return templates.TemplateResponse("index.html", {"request": request})

# @app.get("/auth")
# async def auth(request: Request):
#     return templates.TemplateResponse("auth.html", {"request": request})

# # API to fetch all templates
# @app.get("/templates/")
# def get_templates(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
#     # Get all templates
#     templates = db.query(Template).all()
#     templates_data = [{"id": t.id, "text": t.template_text} for t in templates]

#     # ✅ Correcting user_id reference
#     user_prompts = db.query(UserPrompts).filter(UserPrompts.user_id == current_user.user_id).all()
#     prompts_data = [
#         {"id": p.id, "prompt_text": p.prompt_text, "created_at": p.created_at} 
#         for p in user_prompts
#     ]

#     return {
#         "templates": templates_data,
#         "user_prompts": prompts_data
#     }



# # @app.route("/process_audio", methods=["POST"])
# # def process_audio():
# #     print("Received audio file for processing...")  # Debugging print

# #     # Check if the request contains the file
# #     if "fileInput" not in request.files:
# #         return jsonify({"error": "No file uploaded"}), 400

# #     file = request.files["fileInput"]
# #     print('File name',file)
# #     user_prompt = request.form.get("promptInput","")  # Get user-selected prompt
# #     print(f"User prompt: {user_prompt}")  # Log the prompt

# #     def allowed_file(filename):
# #         ALLOWED_EXTENSIONS = {'mp4', 'avi', 'mov'}
# #         return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# #     # Check if the file is valid
# #     if not file or file.filename == '' or not allowed_file(file.filename):
# #         return jsonify({"error": "Invalid or unsupported file type"}), 400

# #     file_path = os.path.join(app.config["UPLOAD_FOLDER"], secure_filename(file.filename))
# #     print(f"Saving file at: {file_path}")  # Log the file path
# #     file.save(file_path)

# #     try:
# #         # Transcribe the audio using the Whisper model
# #         transcription = transcribe_audio(file_path)
# #         print(f"Transcription result: {transcription}")  # Log transcription

        

# #         soap_note, template_output,json_output= process_data(transcription, user_prompt) #soap_note,  json_output 

    

# #         return jsonify({

# #             "soap_note": soap_note,
# #             "generated_template": template_output,
# #            "json_output": json_output
# #         })
# #     except Exception as e:
# #         print(f"Error during processing: {e}")  # Log any errors in processing
# #         return jsonify({"error": str(e)}), 500
# @app.post("/upload_audio")
# async def upload_audio(
#     fileInput: UploadFile = File(...)
# ):
#     if not allowed_file(fileInput.filename):
#         raise HTTPException(status_code=400, detail="Invalid or unsupported file type")

#     file_path = os.path.join(UPLOAD_FOLDER, fileInput.filename)
    
#     with open(file_path, "wb") as buffer:
#         buffer.write(await fileInput.read())

    
#     transcription = transcribe_audio(file_path)
#     return JSONResponse(content={"transcription": transcription})



# @app.post("/process_audio")
# async def process_text(
#     transcription: str = Form(...),
#     promptInput: str = Form(""),
#     db: Session = Depends(get_db),
#     current_user: User = Depends(get_current_user)
# ):
#     try:
#         new_prompt = UserPrompts(id=str(uuid4()), user_id=current_user.user_id, prompt_text=promptInput)
#         db.add(new_prompt)
#         db.commit()

#         soap_note, template_output, json_output = process_data(transcription, promptInput)

#         return JSONResponse(content={
#             "soap_note": soap_note,
#             "generated_template": template_output,
#             "json_output": json_output
#         })
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))


# # @app.route("/process_text", methods=["POST"])
# # def process_text():
# #     print("got text to process")
# #     text_input = request.form.get("textInput", "")
# #     print(text_input)
# #     user_prompt = request.form.get("promptInputText", "")
# #     print(user_prompt)  # Get user-selected prompt

# #     if not text_input.strip():
# #         return jsonify({"error": "Text input is empty"}), 400

# #     try:
# #         soap_note,template_output, json_output = process_data(text_input, user_prompt) #soap_note, json_output
# #         #print("soap_note",soap_note)
# #         # print("templateoutput",template_output)
# #         #print("json_[ut[u]]",json_output)

# #         return jsonify({
# #             "soap_note": soap_note,
# #             "generated_template": template_output,
# #             "json_output": json_output
# #         })
# #     except Exception as e:
# #         return jsonify({"error": str(e)}), 500
# @app.get("/show_user_templates/")
# def getuser_templates(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
#     # Get all templates  
#     user_prompts = db.query(UserPrompts).filter(UserPrompts.user_id == current_user.user_id).all()
#     prompts_data = [
#         {"id": p.id, "prompt_text": p.prompt_text, "created_at": p.created_at} 
#         for p in user_prompts
#     ]

#     return {

#         "user_prompts": prompts_data                        
#     }
# @app.post('/add_template')
# async def add_templates(
#     promptInput: str = Form(...),  # Make promptInput required
#     db: Session = Depends(get_db),
#     current_user: User = Depends(get_current_user)
# ):
#     try:
#         # Check if a prompt with the same text already exists for this user
#         existing_prompt = db.query(UserPrompts).filter(
#             UserPrompts.user_id == current_user.user_id,
#             UserPrompts.prompt_text == promptInput
#         ).first()

#         if existing_prompt:
#             return {
#                 "message": "Prompt already exists",
#                 "prompt_id": existing_prompt.id,
#                 "status": "exists"
#             }
        
#         new_prompt = UserPrompts(
#             id=str(uuid4()),
#             user_id=current_user.user_id,
#             prompt_text=promptInput
#         )
        
#         db.add(new_prompt)
#         db.commit()
#         db.refresh(new_prompt)  # Refresh to get any database-generated values
        
#         return {
#             "message": "Prompt created successfully",
#             "prompt_id": new_prompt.id,
#             "status": "success"
#         }
#     except Exception as e:
#         db.rollback()
#         raise HTTPException(status_code=400, detail=str(e))

# from fastapi import Depends
# from sqlalchemy.orm import Session
# from uuid import uuid4

# @app.post("/process_text")
# async def process_text(
#     textInput: str = Form(""),
#     promptInputText: str = Form(""),
#     db: Session = Depends(get_db),
#     current_user: User = Depends(get_current_user)  # Get current user
# ):
#     print("Got text to process")
#     print(textInput)
#     print(promptInputText)

#     if not textInput.strip():
#         raise HTTPException(status_code=400, detail="Text input is empty")

#     try:
#         # ✅ Correcting user_id reference
#         new_prompt = UserPrompts(id=str(uuid4()), user_id=current_user.user_id, prompt_text=promptInputText)
#         db.add(new_prompt)
#         db.commit()
#         print(new_prompt)

#         # Assuming process_data is a function that processes the text
#         soap_note, template_output, json_output = process_data(textInput, promptInputText)

#         return JSONResponse(content={
#             "soap_note": soap_note,
#             "generated_template": template_output,
#             "json_output": json_output
#         })
#     except Exception as e:
#         print(f"Error during processing: {e}")
#         raise HTTPException(status_code=500, detail=str(e))

# if __name__ == "__main__":
#     uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)
    

import os
from pydub import AudioSegment
from subprocess import Popen, PIPE
from fastapi import Depends, FastAPI, UploadFile, File, Request, Form, HTTPException
from fastapi.responses import JSONResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import uvicorn
from werkzeug.utils import secure_filename
from faster_whisper import WhisperModel
import subprocess
import requests
import platform
from tqdm import tqdm
from pydub.utils import which
from user_management.middleware import router as user_router, global_auth_dependency
from user_management.restricted_routes import UserAuthMiddleware
from user_management.users import router as user_routes
from user_management.models import get_current_user, UserPrompts
from user_management.utils import User
from sqlalchemy.orm import Session
from medical_templates.models import Template
from fastapi.middleware.cors import CORSMiddleware
from user_management.models import get_db
from uuid import uuid4
import os
os.environ["CUDA_VISIBLE_DEVICES"] = "-1"

def check_and_install_ffmpeg():
    try:
        subprocess.run(["ffmpeg", "-version"], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        print("ffmpeg is already installed on your system.")
    except FileNotFoundError:
        print("ffmpeg is not installed. Attempting to install it...")
        try:
            subprocess.run(["sudo", "apt", "update"], check=True)
            subprocess.run(["sudo", "apt", "install", "-y", "ffmpeg"], check=True)
            print("ffmpeg has been installed successfully!")
        except Exception as e:
            print(f"An error occurred while installing ffmpeg: {e}")
            return False
    
    ffmpeg_path = which("ffmpeg")
    ffprobe_path = which("ffprobe")
    
    if not ffmpeg_path or not ffprobe_path:
        print("Failed to locate ffmpeg or ffprobe for pydub.")
        return False

    AudioSegment.converter = ffmpeg_path
    AudioSegment.ffprobe = ffprobe_path
    print(f"ffmpeg path: {ffmpeg_path}")
    return True

if not check_and_install_ffmpeg():
    print("Failed to install or configure ffmpeg. Exiting...")
    exit(1)

def download_file(url, output_path):
    print(f"Downloading {url}...")
    response = requests.get(url, stream=True)
    response.raise_for_status()  

    total_size = int(response.headers.get('content-length', 0))
    block_size = 64000
    progress_bar = tqdm(total=total_size, unit='B', unit_scale=True, desc=output_path)

    with open(output_path, 'wb') as file:
        for chunk in response.iter_content(chunk_size=block_size):
            if chunk:
                file.write(chunk)
                progress_bar.update(len(chunk))

    progress_bar.close()
    print(f"Downloaded {output_path} successfully.")

def install_ollama():
    try:
        subprocess.run(["ollama", "--version"], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        print("✅ Ollama is already installed.")
    except FileNotFoundError:
        print("⚙️ Ollama is not installed. Installing Ollama...")
        system = platform.system().lower()

        if system == "windows":
            try:
                installer_url = "https://ollama.ai/download/OllamaSetup.exe"
                installer_path = "OllamaSetup.exe"
                download_file(installer_url, installer_path)
                subprocess.run([installer_path, "/S"], check=True)
                os.remove(installer_path)
                print("✅ Ollama installed successfully on Windows.")
            except subprocess.CalledProcessError as e:
                print(f"❌ Failed to install Ollama on Windows: {e}")
        elif system == "linux":
            try:
                subprocess.run("curl -fsSL https://ollama.com/install.sh | sh", shell=True, check=True)
                print("✅ Ollama installed successfully on Ubuntu.")
            except subprocess.CalledProcessError as e:
                print(f"❌ Failed to install Ollama on Ubuntu: {e}")
        elif system == "darwin":
            try:
                subprocess.run("brew install ollama", shell=True, check=True)
                print("✅ Ollama installed successfully on macOS.")
            except subprocess.CalledProcessError as e:
                print(f"❌ Failed to install Ollama on macOS: {e}")
        else:
            print(f"❌ Unsupported OS: {system}")
            exit(1)

install_ollama()
llama_model_name = "llama3.2"
print(f"🚀 Downloading {llama_model_name} using Ollama...")
subprocess.run(["ollama", "pull", llama_model_name], check=True)

app = FastAPI(dependencies=[Depends(global_auth_dependency)])

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.extra["UPLOAD_FOLDER"] = UPLOAD_FOLDER

templates = Jinja2Templates(directory="templates")
app.include_router(user_router) 
app.include_router(user_routes, prefix="")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173","http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="static"), name="static")

CUSTOM_MODEL_DIR = os.path.abspath("whisper-models")
ALLOWED_EXTENSIONS = {'mp4', 'avi', 'mov', 'mkv', 'wmv', 'flv', 'webm', 'mpeg', 'mpg', '3gp', 'ogv', 
                      'wav', 'flac', 'ogg', 'aac', 'm4a','mp3'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def convert_to_mp3(input_path, output_path):
    try:
        file_extension = input_path.rsplit('.', 1)[1].lower() 
        temp_audio = input_path.rsplit('.', 1)[0] + "_audio.wav"  

        probe = subprocess.run(["ffmpeg", "-i", input_path], stderr=subprocess.PIPE, text=True)
        if "Audio:" not in probe.stderr:
            raise RuntimeError(f"Error: No audio stream found in {input_path}")

        subprocess.run(["ffmpeg", "-i", input_path, "-vn", "-acodec", "pcm_s16le", temp_audio, "-y"], check=True)

        audio = AudioSegment.from_file(temp_audio, format="wav")
        audio.export(output_path, format="mp3")

        print(f"Temporary WAV file kept at: {temp_audio}")
        return f"Conversion successful: {output_path}"
    
    except Exception as e:
        raise RuntimeError(f"Error converting {file_extension.upper()} to MP3: {e}")

def llama_to_summarize(text, model="llama3.2"):
    json_prompt = f"""
    Summarize the following medical conversation while preserving all clinically relevant information.
    Maintain the original structure and key details, but remove any redundant or non-essential information.
    Keep all medical terminology, diagnoses, treatments, and patient history intact.
    
    Original Text:
    {text}
    
    Summary:
    """
    try:
        process = Popen(['ollama', 'run', model], stdin=PIPE, stdout=PIPE, stderr=PIPE, text=True, encoding='utf-8')
        stdout, stderr = process.communicate(input=json_prompt)
        if process.returncode != 0:
            raise RuntimeError(f"Error: {stderr.strip()}")
        return stdout.strip()
    except Exception as e:
        return f"Unexpected error: {str(e)}"

def llama_query(user_prompt, context, model="llama3.2"):
    # Enhanced prompt for better template adherence
    combined_prompt = f"""
    You are a medical documentation assistant. Your task is to generate a professional medical document based on the following instructions and clinical context.

    INSTRUCTIONS:
    1. Strictly follow the provided template format
    2. Only include information explicitly mentioned in the clinical context
    3. Maintain professional medical terminology
    4. Do not invent or assume any information not present in the context
    5. Keep the exact structure and section headings from the template

    TEMPLATE TO FOLLOW:
    {user_prompt}

    CLINICAL CONTEXT:
    {context}

    OUTPUT (must follow the template format exactly):
    """
    try:
        process = Popen(['ollama', 'run', model], stdin=PIPE, stdout=PIPE, stderr=PIPE, text=True, encoding='utf-8')
        stdout, stderr = process.communicate(input=combined_prompt)
        if process.returncode != 0:
            raise RuntimeError(f"Error: {stderr.strip()}")
        return stdout.strip()
    except Exception as e:
        return f"Unexpected error: {str(e)}"

def llama_combine(context, model="llama3.2"):
    combined_prompt = f"""
    Combine the following template sections into a single coherent document:
    - Maintain all original section headers and structure
    - Remove any redundant information
    - Ensure consistency across sections
    - Preserve all clinically relevant details
    
    Sections to combine:
    {context}
    """
    try:
        process = Popen(['ollama', 'run', model], stdin=PIPE, stdout=PIPE, stderr=PIPE, text=True, encoding='utf-8')
        stdout, stderr = process.communicate(input=combined_prompt)
        if process.returncode != 0:
            raise RuntimeError(f"Error: {stderr.strip()}")
        return stdout.strip()
    except Exception as e:
        return f"Unexpected error: {str(e)}"

def llama_convert_to_json(template_output, model="llama3.2"):
    json_prompt = f"""
    Convert the following medical document into a well-structured JSON format:
    - Use appropriate nesting for sections and subsections
    - Maintain all original information
    - Use keys that clearly represent the content
    - Format dates consistently
    - Escape special characters properly
    
    Medical Document:
    {template_output}
    
    JSON Output:
    """
    try:
        process = Popen(['ollama', 'run', model], stdin=PIPE, stdout=PIPE, stderr=PIPE, text=True, encoding='utf-8')
        stdout, stderr = process.communicate(input=json_prompt)
        if process.returncode != 0:
            raise RuntimeError(f"Error: {stderr.strip()}")
        return stdout.strip()
    except Exception as e:
        return f"Unexpected error: {str(e)}"

def chunk_text(text, max_words):
    words = text.split()
    return [' '.join(words[i:i + max_words]) for i in range(0, len(words), max_words)]

def generate_template_with_chunks(template_text, summarized_text, model="llama3.2", max_words=350):
    if len(template_text.split()) <= max_words:
        print("Normal method is activated")
        return llama_query(template_text, summarized_text, model)
    
    print("chunk method is activated...")
    chunks = chunk_text(template_text, max_words)
    combined_results = []

    for chunk in chunks:
        chunk_result = llama_query(chunk, summarized_text, model)
        combined_results.append(chunk_result)

    final_result = llama_combine("\n\n".join(combined_results).strip(), model)
    return final_result

def load_whisper(model_size="small"):
    print(f"Loading Whisper model '{model_size}' from: {CUSTOM_MODEL_DIR}")
    model = WhisperModel(model_size, download_root=CUSTOM_MODEL_DIR)
    print(f"Whisper '{model_size}' model loaded successfully.")
    return model

def transcribe_audio(mp4_path):
    try:
        print(f"Processing file: {mp4_path}")
        model = load_whisper()
        print("Whisper model loaded successfully.")
        
        music_folder = os.path.join(os.getcwd(), "audio files")
        os.makedirs(music_folder, exist_ok=True)
        print(f"Audio folder created/exists at: {music_folder}")

        file_ext = os.path.splitext(mp4_path)[1].lower()
        mp3_path = os.path.join(music_folder, "output_audio.mp3")

        if file_ext == ".mp3":
            mp3_path = mp4_path
            print("Using uploaded MP3 file directly for transcription.")
        else:
            convert_to_mp3(mp4_path, mp3_path)
            print(f"{file_ext.upper()} file converted to MP3 at: {mp3_path}")

        segments, info = model.transcribe(mp3_path)
        transcription_text = " ".join(segment.text for segment in segments)
        
        print(f"Transcription result: {transcription_text}")
        return transcription_text

    except Exception as e:
        print(f"Error during transcription: {e}")
        return f"Error during transcription: {e}"

def process_data(data, user_prompt):
    summarized_text = llama_to_summarize(data)
    print("Summarized Text:", summarized_text)
    template_output = generate_template_with_chunks(user_prompt, summarized_text)
    print("Template Output:", template_output)
    json_output = llama_convert_to_json(template_output)
    print("JSON Output:", json_output)
    return template_output, json_output

@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/auth")
async def auth(request: Request):
    return templates.TemplateResponse("auth.html", {"request": request})

@app.get("/templates/")
def get_templates(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    templates = db.query(Template).all()
    templates_data = [{"id": t.id, "text": t.template_text} for t in templates]

    user_prompts = db.query(UserPrompts).filter(UserPrompts.user_id == current_user.user_id).all()
    prompts_data = [
        {"id": p.id, "prompt_text": p.prompt_text, "created_at": p.created_at} 
        for p in user_prompts
    ]

    return {
        "templates": templates_data,
        "user_prompts": prompts_data
    }

@app.get("/show_user_templates/")
def getuser_templates(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    user_prompts = db.query(UserPrompts).filter(UserPrompts.user_id == current_user.user_id).all()
    prompts_data = [
        {"id": p.id, "prompt_text": p.prompt_text, "created_at": p.created_at} 
        for p in user_prompts
    ]

    return {"user_prompts": prompts_data}

@app.post("/upload_audio")
async def upload_audio(
    fileInput: UploadFile = File(...)
):
    if not allowed_file(fileInput.filename):
        raise HTTPException(status_code=400, detail="Invalid or unsupported file type")

    file_path = os.path.join(UPLOAD_FOLDER, fileInput.filename)
    
    with open(file_path, "wb") as buffer:
        buffer.write(await fileInput.read())

    transcription = transcribe_audio(file_path)
    return JSONResponse(content={"transcription": transcription})

@app.post("/process_audio")
async def process_audio(
    transcription: str = Form(...),
    promptInput: str = Form(""),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    try:
        existing_prompt = db.query(UserPrompts).filter(
            UserPrompts.user_id == current_user.user_id,
            UserPrompts.prompt_text == promptInput
        ).first()

        new_prompt = UserPrompts(id=str(uuid4()), user_id=current_user.user_id, prompt_text=promptInput)
        db.add(new_prompt)
        db.commit()

        template_output, json_output = process_data(transcription, promptInput)

        return JSONResponse(content={
            "soap_note": template_output,
            "json_output": json_output
        })
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post('/add_template')
async def add_templates(
    promptInput: str = Form(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    try:
        existing_prompt = db.query(UserPrompts).filter(
            UserPrompts.user_id == current_user.user_id,
            UserPrompts.prompt_text == promptInput
        ).first()

        if existing_prompt:
            return {
                "message": "Prompt already exists",
                "prompt_id": existing_prompt.id,
                "status": "exists"
            }
        
        new_prompt = UserPrompts(
            id=str(uuid4()),
            user_id=current_user.user_id,
            prompt_text=promptInput
        )
        
        db.add(new_prompt)
        db.commit()
        db.refresh(new_prompt)
        
        return {
            "message": "Prompt created successfully",
            "prompt_id": new_prompt.id,
            "status": "success"
        }
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/process_text")
async def process_text(
    textInput: str = Form(""),
    promptInputText: str = Form(""),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if not textInput.strip():
        raise HTTPException(status_code=400, detail="Text input is empty")

    try:
        new_prompt = UserPrompts(id=str(uuid4()), user_id=current_user.user_id, prompt_text=promptInputText)
        db.add(new_prompt)
        db.commit()

        template_output, json_output = process_data(textInput, promptInputText)

        return JSONResponse(content={
            "soap_note": template_output,
            "json_output": json_output
        })
    except Exception as e:
        print(f"Error during processing: {e}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)
    