## Leaf Disease Detection using EfficientNet and TensorFlow

 The system identifies plant leaf diseases using a deep learning model based on EfficientNetB0. It integrates a Streamlit web application for user interaction, a TensorFlow-based prediction pipeline, and structured disease information to assist end users.

The repository contains only the source code to keep it lightweight. Large files such as datasets, trained models, TFLite models, and virtual environments are excluded.

### Key Features

* Detects multiple plant diseases including Tomato, Potato, Rice, and others
* Uses EfficientNetB0 with transfer learning for accurate predictions
* Optimized inference pipeline for fast results
* Streamlit-based web interface for image upload and prediction
* Displays disease name, confidence score, symptoms, causes, and treatment advice
* Includes script to convert the trained model to TFLite for mobile deployment

### Model Details

* Architecture: EfficientNetB0 (transfer learning)
* Image size: 224 × 224
* Optimizer: Adam
* Loss function: Categorical Crossentropy
* Metric: Accuracy

Training is performed using `train_efficientnet.py`, and model conversion to TFLite is handled by `convert_to_tflite.py`.

### Running the Application

Install dependencies using:

```
pip install -r requirements.txt
```

Run the Streamlit app with:

```
streamlit run app.py
```

Users can upload a leaf image to receive a predicted disease label along with confidence percentage and detailed information.

