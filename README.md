# Image Recognition Model 

### - aryam yahya aseiri - ###


This project was created using Google Teachable Machine to classify images into two classes.

## Classes
- Cups
- Pines

## Files
- `model/keras_model.h5` : Trained model
- `labels.txt` : Class labels
- `predict.py` : Python script for loading the model and predicting an image
- `test.jpg` : Sample image used for testing

## Requirements

Install the required libraries:

```bash
pip install tensorflow pillow numpy
```

## How to Run

Run the following command:

```bash
python predict.py
```

The program will load the trained model, read `test.jpg`, and print the predicted class with the confidence score.

## Output Example

```
Prediction: Cups
Confidence: 0.9999
```