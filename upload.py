from flask import Flask, request, jsonify
from flask_cors import CORS # type: ignore
from tensorflow.keras.models import load_model # type: ignore
from tensorflow.keras.preprocessing import image # type: ignore
import numpy as np # type: ignore
from PIL import Image # type: ignore

app = Flask(__name__)
CORS(app)

model = load_model('path/to/your/model.h5')

def preprocess_image(img):
    img = img.resize((224, 224))  
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array /= 255.0  
    return img_array

@app.route('/api/analyze', methods=['POST'])
def analyze_image():
    if 'image' not in request.files:
        return jsonify({"message": "No image uploaded"}), 400

    img_file = request.files['image']
    if img_file.filename == '':
        return jsonify({"message": "No selected file"}), 400

    try:
        img = Image.open(img_file.stream)  
        processed_img = preprocess_image(img)  

        prediction = model.predict(processed_img)
        
        tumor_present = prediction[0][0] > 0.5  

        if tumor_present:
            return jsonify({"message": "Brain tumor detected!"})


        else:
            return jsonify({"message": "No brain tumor detected."})
    except Exception as e:
        return jsonify({"message": f"Error processing image: {str(e)}"}), 500

if __name__ == '__main__':
    app.run(debug=True)
