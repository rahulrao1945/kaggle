#!/usr/bin/env python
"""
Cat vs Dog Classification - Model Training Script
Author: B.Tech CSE Student Portfolio
This script trains both a custom CNN model and a MobileNetV2 Transfer Learning model,
evaluates them, and saves the trained weights for web app deployment.
"""

import os
import tensorflow as tf
from tensorflow.keras.models import Sequential, Model
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout, GlobalAveragePooling2D
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau

# Hyperparameters
IMG_HEIGHT = 150
IMG_WIDTH = 150
BATCH_SIZE = 32
EPOCHS_CNN = 10
EPOCHS_MB = 5

def setup_dataset():
    """Downloads and extracts the dataset if not present, returning directory paths."""
    print("Checking dataset status...")
    
    # Check for Kaggle or Local folders
    if os.path.exists('/kaggle/input'):
        base_dir = None
        for root, dirs, files in os.walk('/kaggle/input'):
            if 'train' in dirs and 'validation' in dirs:
                base_dir = root
                break
    else:
        base_dir = None
        
    if not base_dir:
        # Check if downloaded in local directory
        local_extracted = os.path.join(os.getcwd(), 'cats_and_dogs_filtered')
        if os.path.exists(local_extracted):
            base_dir = local_extracted
            print(f"Using local extracted dataset at: {base_dir}")
        else:
            print("Downloading cats_and_dogs_filtered dataset...")
            _url = 'https://storage.googleapis.com/mledu-datasets/cats_and_dogs_filtered.zip'
            path_to_zip = tf.keras.utils.get_file('cats_and_dogs_filtered.zip', origin=_url, extract=True)
            base_dir = os.path.join(os.path.dirname(path_to_zip), 'cats_and_dogs_filtered')
            print(f"Dataset extracted to: {base_dir}")
            
    return os.path.join(base_dir, 'train'), os.path.join(base_dir, 'validation')

def build_custom_cnn():
    """Constructs the custom CNN sequential architecture."""
    print("Building Custom CNN Architecture...")
    model = Sequential([
        Conv2D(32, (3, 3), activation='relu', input_shape=(IMG_HEIGHT, IMG_WIDTH, 3)),
        MaxPooling2D(2, 2),
        
        Conv2D(64, (3, 3), activation='relu'),
        MaxPooling2D(2, 2),
        
        Conv2D(128, (3, 3), activation='relu'),
        MaxPooling2D(2, 2),
        
        Conv2D(128, (3, 3), activation='relu'),
        MaxPooling2D(2, 2),
        
        Flatten(),
        Dropout(0.5),
        Dense(512, activation='relu'),
        Dense(1, activation='sigmoid')
    ])
    return model

def build_mobilenet_model():
    """Constructs the Transfer Learning architecture with MobileNetV2."""
    print("Building MobileNetV2 Transfer Learning Architecture...")
    base_model = tf.keras.applications.MobileNetV2(
        input_shape=(IMG_HEIGHT, IMG_WIDTH, 3),
        include_top=False,
        weights='imagenet'
    )
    base_model.trainable = False  # Freeze pretrained weights
    
    inputs = tf.keras.Input(shape=(IMG_HEIGHT, IMG_WIDTH, 3))
    # MobileNetV2 pre-processing layer scales [0-255] to [-1, 1]
    x = tf.keras.applications.mobilenet_v2.preprocess_input(inputs * 255.0)
    x = base_model(x, training=False)
    x = GlobalAveragePooling2D()(x)
    x = Dropout(0.2)(x)
    outputs = Dense(1, activation='sigmoid')(x)
    
    return Model(inputs=inputs, outputs=outputs)

def train_model(model, train_gen, val_gen, epochs, model_name):
    """Compiles and trains the given model, then saves it to disk."""
    print(f"\n--- Training {model_name} ---")
    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=1e-4),
        loss='binary_crossentropy',
        metrics=['accuracy']
    )
    
    callbacks = [
        EarlyStopping(monitor='val_loss', patience=3, restore_best_weights=True, verbose=1),
        ReduceLROnPlateau(monitor='val_loss', factor=0.2, patience=2, min_lr=1e-6, verbose=1)
    ]
    
    model.fit(
        train_gen,
        epochs=epochs,
        validation_data=val_gen,
        steps_per_epoch=train_gen.samples // BATCH_SIZE,
        validation_steps=val_gen.samples // BATCH_SIZE,
        callbacks=callbacks,
        verbose=1
    )
    
    save_path = f"{model_name.lower().replace(' ', '_')}.h5"
    model.save(save_path)
    print(f"Model saved successfully to {save_path}")
    return model

def main():
    # Setup dataset
    train_dir, val_dir = setup_dataset()
    
    # Preprocessing and Augmentation
    train_datagen = ImageDataGenerator(
        rescale=1./255,
        rotation_range=40,
        width_shift_range=0.2,
        height_shift_range=0.2,
        shear_range=0.2,
        zoom_range=0.2,
        horizontal_flip=True,
        fill_mode='nearest'
    )
    
    val_datagen = ImageDataGenerator(rescale=1./255)
    
    train_generator = train_datagen.flow_from_directory(
        directory=train_dir,
        target_size=(IMG_HEIGHT, IMG_WIDTH),
        batch_size=BATCH_SIZE,
        class_mode='binary'
    )
    
    val_generator = val_datagen.flow_from_directory(
        directory=val_dir,
        target_size=(IMG_HEIGHT, IMG_WIDTH),
        batch_size=BATCH_SIZE,
        class_mode='binary',
        shuffle=False
    )
    
    # 1. Custom CNN
    cnn_model = build_custom_cnn()
    train_model(cnn_model, train_generator, val_generator, EPOCHS_CNN, "Custom CNN Model")
    
    # 2. MobileNetV2
    mb_model = build_mobilenet_model()
    train_model(mb_model, train_generator, val_generator, EPOCHS_MB, "MobileNet Transfer Model")
    
    print("\nTraining completed successfully! Both models are ready for deployment.")

if __name__ == "__main__":
    main()
