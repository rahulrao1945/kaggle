import streamlit as st
import tensorflow as tf
from PIL import Image
import numpy as np
import os
import cv2

# Set Page Config
st.set_page_config(
    page_title="Pet Classifier AI - Cat vs Dog Classification",
    page_icon="🐾",
    layout="centered",
    initial_sidebar_state="expanded"
)

# Custom Styling (Glassmorphism & Harmonious Gradients)
st.markdown("""
<style>
    .main {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    .stApp {
        background: transparent;
    }
    h1 {
        color: #1e3d59;
        font-family: 'Outfit', sans-serif;
        font-weight: 700;
        text-align: center;
        margin-bottom: 5px;
    }
    h3 {
        color: #17b978;
        font-family: 'Outfit', sans-serif;
        text-align: center;
        font-weight: 400;
    }
    .stButton>button {
        background-color: #1e3d59;
        color: white;
        border-radius: 8px;
        padding: 10px 24px;
        border: none;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        background-color: #17b978;
        transform: translateY(-2px);
    }
    .css-1r6g72h {
        border-radius: 12px;
        background-color: rgba(255, 255, 255, 0.7);
        backdrop-filter: blur(10px);
        padding: 20px;
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.15);
    }
</style>
""", unsafe_allow_html=True)

# Application Header
st.markdown("<h1>🐾 Pet Classifier AI</h1>", unsafe_allow_html=True)
st.markdown("<h3>Convolutional Neural Networks & Transfer Learning</h3>", unsafe_allow_html=True)
st.markdown("---")

# Sidebar Configuration
st.sidebar.image("https://images.unsplash.com/photo-1543466835-00a7907e9de1?q=80&w=200&auto=format&fit=crop", use_container_width=True)
st.sidebar.title("Configuration ⚙️")

# Model Selection
model_choice = st.sidebar.selectbox(
    "Choose Classification Model:",
    ["MobileNetV2 (Transfer Learning)", "Custom CNN (From Scratch)"]
)

# Hyperparameters summary in sidebar
st.sidebar.markdown("""
### Model Specifications
- **Input Size:** 150x150 pixels (RGB)
- **Output Layer:** Sigmoid (Probability [0, 1])
- **Dataset:** Cats vs Dogs Filtered
""")

# Load Models (Cached for Performance)
@st.cache_resource
def load_classification_model(model_name):
    # Mapping model name to path
    if model_name == "Custom CNN (From Scratch)":
        file_path = "custom_cnn_model.h5"
        fallback_msg = "Custom CNN weight file not found."
    else:
        file_path = "mobilenet_transfer_model.h5"
        fallback_msg = "MobileNetV2 Transfer weight file not found."
        
    if os.path.exists(file_path):
        try:
            model = tf.keras.models.load_model(file_path)
            return model, False # Model loaded successfully, no fallback
        except Exception as e:
            st.error(f"Error loading {file_path}: {e}")
            
    # Fallback simulation if model files are missing
    # To ensure the app remains interactive, we construct a raw base model
    if model_name == "MobileNetV2 (Transfer Learning)":
        # Build base MobileNetV2 on-the-fly with ImageNet weights to act as fallback
        base_model = tf.keras.applications.MobileNetV2(
            input_shape=(150, 150, 3),
            include_top=False,
            weights='imagenet'
        )
        base_model.trainable = False
        inputs = tf.keras.Input(shape=(150, 150, 3))
        x = tf.keras.applications.mobilenet_v2.preprocess_input(inputs * 255.0)
        x = base_model(x, training=False)
        x = tf.keras.layers.GlobalAveragePooling2D()(x)
        x = tf.keras.layers.Dropout(0.2)(x)
        outputs = tf.keras.layers.Dense(1, activation='sigmoid')(x)
        fallback_model = tf.keras.Model(inputs=inputs, outputs=outputs)
        fallback_model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
        return fallback_model, True
    else:
        # Fallback Custom CNN (built and compiled, but with random initialized weights)
        from tensorflow.keras.models import Sequential
        from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout
        model = Sequential([
            Conv2D(32, (3, 3), activation='relu', input_shape=(150, 150, 3)),
            MaxPooling2D(2, 2),
            Conv2D(64, (3, 3), activation='relu'),
            MaxPooling2D(2, 2),
            Flatten(),
            Dropout(0.5),
            Dense(128, activation='relu'),
            Dense(1, activation='sigmoid')
        ])
        model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
        return model, True

# Load selected model
model, is_fallback = load_classification_model(model_choice)

# Warning notifications
if is_fallback:
    st.warning(f"⚠️ **Notice:** Trained weight files not found. Using an untrained or base-pretrained model as placeholder. To deploy fully optimized weights, execute: `python train.py` in your terminal.")

# Image Upload Interface
uploaded_file = st.file_uploader(
    "Upload a Cat or Dog Image (JPG, JPEG, PNG)...",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
    # Read uploaded file
    image = Image.open(uploaded_file)
    
    # Create two columns layout
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.image(image, caption="Uploaded Image", use_container_width=True)
        
    with col2:
        st.markdown("### Model Predictions & Analysis")
        with st.spinner("Processing Image and Running Inference..."):
            # Image Preprocessing to match training format
            # Resize image to 150x150
            img = np.array(image.convert('RGB'))
            img_resized = cv2.resize(img, (150, 150))
            # Rescale values to [0, 1]
            img_normalized = img_resized / 255.0
            # Add batch dimension [1, 150, 150, 3]
            img_batch = np.expand_dims(img_normalized, axis=0)
            
            # Predict probability
            prediction = model.predict(img_batch)[0][0]
            
            # Display results
            if prediction > 0.5:
                label = "Dog 🐶"
                confidence = prediction * 100
                color = "#2E7D32" # Green
            else:
                label = "Cat 🐱"
                confidence = (1.0 - prediction) * 100
                color = "#1565C0" # Blue
                
            st.markdown(f"#### Predicted Class: <span style='color:{color}; font-size:24px; font-weight:bold;'>{label}</span>", unsafe_allow_html=True)
            st.markdown(f"**Confidence Score:** `{confidence:.2f}%`")
            
            # Visualize confidence meter bar
            st.progress(float(prediction))
            st.write(f"📊 Probability breakdown: `{prediction:.4f}` (Values near 0 indicate Cat, near 1 indicate Dog)")
            
            # Add context explaining prediction logic
            st.info("ℹ️ Predictions are generated by passing the image through the convolutional layers to extract features, flattened, and evaluated using a Sigmoid activation head outputting binary classifications.")
else:
    # Interface when no image is uploaded
    st.info("💡 **Getting Started:** Upload an image file of a cat or dog above, select your model on the sidebar, and let the neural network classify it!")
    
    # Show dummy templates for users to understand app capabilities
    st.markdown("### 📊 Sample Showcase Structure")
    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown("🌐 **Custom CNN Performance**")
        st.write("Baseline model developed from scratch. Great for learning network architectures.")
    with col_b:
        st.markdown("⚡ **MobileNetV2 Transfer Learning**")
        st.write("State-of-the-art weights pre-trained on ImageNet. High precision, fast inference.")
