#  Brain Tumor Detection 

Brain Tumor Detection is a Python + Deep Learning project that analyzes MRI brain images and predicts whether a tumor is present. The system processes images, applies a trained model, and displays results through a simple Flask web interface. All MRI images used by the project are stored in the BTD IMAGES folder, and running app.py launches the application on a localhost link.


##  Project Structure

```
Brain Tumor Detection/
│── app.py                 # Main Flask application (runs localhost)
│── upload.py              # Handles image upload and processing
│── BTD IMAGES/            # MRI images used in the project
│── templates/             # HTML templates (UI pages)
│── README.md
```

##  How to Run
1. Install dependencies:
```bash
pip install flask opencv-python numpy tensorflow
```

Run the application:
```
python app.py
```
Open the link shown in the terminal:
```
http://127.0.0.1:5000/
```
## Description

Brain Tumor Detection uses MRI images to classify whether a tumor is present.
It processes the input image using Python and computer vision.
The system analyzes MRI patterns using a trained deep-learning model.
Results are displayed instantly on a web interface.
This project is useful for medical research, educational purposes, and early tumor detection workflows.

## License

This project is for educational and research purposes.

## Author

Mandadapu Kinnera
