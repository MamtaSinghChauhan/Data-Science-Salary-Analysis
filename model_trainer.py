import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
from tensorflow.keras.applications import MobileNetV2
import numpy as np
import os

class FireSmokeModelTrainer:
    """
    Model trainer for fire and smoke detection
    Uses transfer learning with MobileNetV2
    """
    
    def __init__(self, img_size=(224, 224)):
        self.img_size = img_size
        self.model = None
        
    def create_model(self, num_classes=3):
        """
        Create CNN model using transfer learning
        
        Args:
            num_classes (int): Number of classes (normal, fire, smoke)
        
        Returns:
            keras.Model: Compiled model
        """
        # Load pre-trained MobileNetV2
        base_model = MobileNetV2(
            input_shape=(*self.img_size, 3),
            include_top=False,
            weights='imagenet'
        )
        
        # Freeze base model layers
        base_model.trainable = False
        
        # Create new model
        inputs = keras.Input(shape=(*self.img_size, 3))
        
        # Preprocessing
        x = layers.Rescaling(1./255)(inputs)
        
        # Base model
        x = base_model(x, training=False)
        
        # Custom layers
        x = layers.GlobalAveragePooling2D()(x)
        x = layers.Dropout(0.2)(x)
        x = layers.Dense(128, activation='relu')(x)
        x = layers.Dropout(0.2)(x)
        outputs = layers.Dense(num_classes, activation='softmax')(x)
        
        model = keras.Model(inputs, outputs)
        
        # Compile model
        model.compile(
            optimizer=keras.optimizers.Adam(learning_rate=0.001),
            loss='categorical_crossentropy',
            metrics=['accuracy']
        )
        
        self.model = model
        return model
    
    def train_model(self, train_data, val_data, epochs=10):
        """
        Train the model
        
        Args:
            train_data: Training dataset
            val_data: Validation dataset
            epochs (int): Number of training epochs
        """
        if self.model is None:
            self.create_model()
        
        history = self.model.fit(
            train_data,
            validation_data=val_data,
            epochs=epochs,
            callbacks=[
                keras.callbacks.EarlyStopping(
                    monitor='val_loss',
                    patience=3,
                    restore_best_weights=True
                ),
                keras.callbacks.ReduceLROnPlateau(
                    monitor='val_loss',
                    factor=0.5,
                    patience=2
                )
            ]
        )
        
        return history
    
    def save_model(self, path='models/fire_smoke_model.h5'):
        """Save trained model"""
        os.makedirs(os.path.dirname(path), exist_ok=True)
        self.model.save(path)
        print(f"Model saved to {path}")
    
    def load_model(self, path='models/fire_smoke_model.h5'):
        """Load trained model"""
        self.model = keras.models.load_model(path)
        print(f"Model loaded from {path}")
        return self.model
    
    def create_simple_model_for_demo(self):
        """
        Create a simple pre-trained model for demonstration
        This is used when you don't have training data
        """
        model = self.create_model(num_classes=3)
        
        # Save the model architecture
        os.makedirs('models', exist_ok=True)
        model.save('models/fire_smoke_model.h5')
        
        print("Demo model created and saved!")
        print("Note: This model needs to be trained with actual fire/smoke images for real detection.")
        
        return model

if __name__ == "__main__":
    # Create demo model
    trainer = FireSmokeModelTrainer()
    trainer.create_simple_model_for_demo()
    print("\n✅ Model architecture created successfully!")
    print("📝 To train with real data, prepare a dataset with 'normal', 'fire', and 'smoke' folders.")
