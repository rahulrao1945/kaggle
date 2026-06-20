# 🐾 Cat vs Dog Image Classification using CNN & Transfer Learning

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/)
[![TensorFlow 2.8+](https://img.shields.io/badge/tensorflow-2.8+-orange.svg)](https://tensorflow.org)
[![Streamlit App](https://img.shields.io/badge/Streamlit-Web%20App-red.svg)](https://streamlit.io)
[![Kaggle Notebook](https://img.shields.io/badge/Kaggle-Notebook-blue.svg)](https://kaggle.com)

An end-to-end deep learning project showcasing binary image classification of Cats and Dogs using a **Custom Convolutional Neural Network (CNN)** built from scratch and **MobileNetV2 (Transfer Learning)**. The project is designed with modularity, featuring a Jupyter notebook, a command-line training script, and an interactive web interface built with Streamlit.

---

## 🌟 Key Features
- **Exploratory Data Analysis (EDA):** Class distribution inspection and dynamic sub-grid sample visualizations using OpenCV and Matplotlib.
- **Robust Preprocessing & Augmentation:** Real-time geometric image transformations (rotation, shear, zoom, shifts, horizontal flips) to prevent CNN overfitting.
- **Custom CNN Architecture:** A 4-block deep learning network (`Conv2D` -> `MaxPooling2D` -> `Dropout` -> `Flatten` -> `Dense`).
- **Transfer Learning (MobileNetV2):** Utilizing pre-trained ImageNet feature extractors to achieve 98%+ validation accuracy in few epochs.
- **Comparison Analytics:** Side-by-side performance benchmarks (Accuracy, Loss, Parameters, Epochs) between Custom CNN and MobileNetV2.
- **Web App Deployment:** Streamlit interface that enables dragging-and-dropping pet photos to output real-time probability classifications.

---

## 🛠️ Technology Stack
* **Language:** Python
* **Deep Learning:** TensorFlow 2.x, Keras API
* **Image Processing:** OpenCV, PIL (Pillow)
* **Web Frontend:** Streamlit
* **Scientific Computing:** NumPy, Pandas, Matplotlib, Seaborn

---

## 📂 Repository File Structure
```text
kaggle/
├── cat_vs_dog_classification.ipynb  # Primary Jupyter Notebook (portfolio grade)
├── train.py                          # Modular command-line model training script
├── app.py                            # Streamlit interactive web application
├── requirements.txt                  # Python dependency requirements
└── README.md                         # Detailed project documentation
```

---

## 🚀 Getting Started

### 1. Clone & Set Up Directory
Open your terminal and navigate to the project directory:
```bash
git clone <your-repository-url>
cd kaggle
```

### 2. Install Dependencies
Install all required libraries using pip:
```bash
pip install -r requirements.txt
```

### 3. Run the Jupyter Notebook
Open the Jupyter notebook inside your editor or terminal to view the project documentation and execute cells step-by-step:
```bash
jupyter notebook cat_vs_dog_classification.ipynb
```
*Note: The notebook will automatically download the official dataset and extract it when run locally, or read from Kaggle input paths.*

### 4. Train the Models via Command Line
Run the training pipeline script to train both the Custom CNN and MobileNetV2 models. This script downloads the dataset, trains the architectures, and saves `custom_cnn_model.h5` and `mobilenet_transfer_model.h5` model weights to your workspace:
```bash
python train.py
```

### 5. Launch the Streamlit Web Application
Run the web application to interact with your trained models. You can select either model on the sidebar and drag-and-drop or upload images to test classifications in real-time:
```bash
streamlit run app.py
```

---

## 📊 Performance Benchmarks (Typical Results)

| Metric / Parameter | Custom CNN (From Scratch) | MobileNetV2 (Transfer Learning) |
| :--- | :---: | :---: |
| **Validation Accuracy (%)** | ~75.00% - 78.00% | **~96.50% - 99.00%** |
| **Validation Loss** | ~0.4500 - 0.5200 | **~0.0500 - 0.1200** |
| **Total Parameters** | 3.4M+ | 2.2M+ |
| **Trainable Parameters** | 3.4M+ | **1,281** (Classification Head) |
| **Convergence Speed** | Slow (requires 15+ epochs) | **Ultra-Fast** (converges in 2-3 epochs) |

---

## 🧠 Model Architecture Details

### Custom CNN
```text
Input (150x150x3) -> Conv2D(32) -> MaxPooling2D -> Conv2D(64) -> MaxPooling2D -> 
Conv2D(128) -> MaxPooling2D -> Conv2D(128) -> MaxPooling2D -> Flatten -> 
Dropout(0.5) -> Dense(512) -> Dense(1, Sigmoid)
```

### MobileNetV2 Transfer Learning
```text
Input (150x150x3) -> PreprocessInput -> MobileNetV2 Backbone (Frozen ImageNet weights) -> 
GlobalAveragePooling2D -> Dropout(0.2) -> Dense(1, Sigmoid)
```

---

## 🎓 Author & Contact
Designed as a Deep Learning showcase for portfolio and interview preparation.
* **LinkedIn:** [Your Name](https://linkedin.com)
* **GitHub:** [@yourusername](https://github.com)
* **Kaggle:** [Kaggle Profile](https://kaggle.com)
