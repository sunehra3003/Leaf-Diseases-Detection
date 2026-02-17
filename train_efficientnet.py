import os
import json
import numpy as np
import tensorflow as tf
from tensorflow.keras import layers, models
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau, ModelCheckpoint
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications.efficientnet import EfficientNetB0, preprocess_input

# ------------------ CONFIG ------------------
DATA_DIR = "PlantVillage"   # folder with class subfolders
IMG_SIZE = (224, 224)
BATCH_SIZE = 32
VAL_SPLIT = 0.2
SEED = 42

EPOCHS_PHASE1 = 8    # transfer learning (base frozen)
EPOCHS_PHASE2 = 12   # fine-tuning (top layers unfrozen)

MODEL_PATH = "best_model.h5"
LABELS_PATH = "labels.json"

# ------------------ GPU LIMIT (optional) ------------------
# You are on CPU, so this does nothing, but it's safe:
tf.get_logger().setLevel("INFO")

# ------------------ DATA GENERATORS ------------------
# Use EfficientNet's preprocess_input instead of rescale=1./255

train_datagen = ImageDataGenerator(
    preprocessing_function=preprocess_input,
    validation_split=VAL_SPLIT,
    rotation_range=25,
    width_shift_range=0.15,
    height_shift_range=0.15,
    shear_range=0.1,
    zoom_range=0.15,
    horizontal_flip=True,
    vertical_flip=False,
    fill_mode="nearest"
)

val_datagen = ImageDataGenerator(
    preprocessing_function=preprocess_input,
    validation_split=VAL_SPLIT
)

train_data = train_datagen.flow_from_directory(
    DATA_DIR,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    subset="training",
    shuffle=True,
    seed=SEED
)

val_data = val_datagen.flow_from_directory(
    DATA_DIR,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    subset="validation",
    shuffle=False,
    seed=SEED
)

num_classes = train_data.num_classes
print("\nNumber of classes:", num_classes)

# ------------------ SAVE LABELS (index -> class name) ------------------
idx_to_class = {v: k for k, v in train_data.class_indices.items()}
labels = [idx_to_class[i] for i in range(len(idx_to_class))]
with open(LABELS_PATH, "w") as f:
    json.dump(labels, f)
print("Saved labels to", LABELS_PATH)

# ------------------ CLASS WEIGHTS (for imbalance) ------------------
# train_data.classes is an array of class indices for each image
class_counts = np.bincount(train_data.classes)
total_samples = len(train_data.classes)

class_weights = {}
for i, count in enumerate(class_counts):
    # inverse frequency formula
    class_weights[i] = total_samples / (len(class_counts) * count)

print("Class weights:", class_weights)

# ------------------ BUILD EFFICIENTNET MODEL ------------------
base_model = EfficientNetB0(
    include_top=False,
    weights="imagenet",
    input_shape=(IMG_SIZE[0], IMG_SIZE[1], 3)
)

base_model.trainable = False  # Phase 1: freeze base

inputs = layers.Input(shape=(IMG_SIZE[0], IMG_SIZE[1], 3))
x = base_model(inputs, training=False)
x = layers.GlobalAveragePooling2D()(x)
x = layers.Dropout(0.3)(x)
outputs = layers.Dense(num_classes, activation="softmax")(x)

model = models.Model(inputs, outputs)

# Label smoothing helps avoid over-confident wrong predictions
loss_fn = tf.keras.losses.CategoricalCrossentropy(label_smoothing=0.1)

model.compile(
    optimizer=tf.keras.optimizers.Adam(learning_rate=1e-3),
    loss=loss_fn,
    metrics=["accuracy"]
)

model.summary()

# ------------------ CALLBACKS ------------------
early_stop = EarlyStopping(
    monitor="val_accuracy",
    patience=5,
    restore_best_weights=True,
    verbose=1
)

lr_scheduler = ReduceLROnPlateau(
    monitor="val_loss",
    factor=0.5,
    patience=2,
    min_lr=1e-6,
    verbose=1
)

checkpoint = ModelCheckpoint(
    MODEL_PATH,
    monitor="val_accuracy",
    save_best_only=True,
    verbose=1
)

callbacks = [early_stop, lr_scheduler, checkpoint]

# ------------------ TRAINING PHASE 1 (frozen base) ------------------
print("\n====== PHASE 1: Train top classifier (base frozen) ======\n")

history1 = model.fit(
    train_data,
    epochs=EPOCHS_PHASE1,
    validation_data=val_data,
    class_weight=class_weights,
    callbacks=callbacks
)

# ------------------ TRAINING PHASE 2 (fine-tuning) ------------------
print("\n====== PHASE 2: Fine-tune top EfficientNet layers ======\n")

# Unfreeze the top part of the base model
base_model.trainable = True
fine_tune_at = len(base_model.layers) // 2  # unfreeze top 50%

for layer in base_model.layers[:fine_tune_at]:
    layer.trainable = False
for layer in base_model.layers[fine_tune_at:]:
    layer.trainable = True

model.compile(
    optimizer=tf.keras.optimizers.Adam(learning_rate=1e-4),
    loss=loss_fn,
    metrics=["accuracy"]
)

history2 = model.fit(
    train_data,
    epochs=EPOCHS_PHASE2,
    validation_data=val_data,
    class_weight=class_weights,
    callbacks=callbacks
)

print("\nTraining finished. Best model saved to", MODEL_PATH)
