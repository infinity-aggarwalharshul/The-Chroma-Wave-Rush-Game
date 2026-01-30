# Chromawave Rush: Development Deep-Dive

This document provides a technical overview of the game's architecture and the AI Cortex engine.

## 🏗️ Architecture Overview

Chromawave Rush is a vanilla JavaScript application that utilizes `Three.js` for 3D rendering and the Web Audio/Speech APIs for immersion.

### Core Modules

- **Engine**: Handles the `Three.js` scene, camera, and renderer.
- **Game**: The main state machine (Menu -> Playing -> Game Over).
- **Cortex**: The Markov Chain logic for player prediction.
- **AudioEngine**: Procedural music synthesis.
- **Narrator**: NLP-based voice feedback.

## 🧠 AI Cortex: Markov Chain Implementation

The "Cortex" is a first-order Markov Chain model.

### How it works:

1. **Lane Tracking**: The game tracks which of the 5 lanes the player occupies.
2. **Transition Matrix**: A 5x5 matrix stores probabilities of moving from `Lane A` to `Lane B`.
3. **Learning Rate**: Each move updates the matrix by adjusting probabilities (defined by `learningRate: 0.1`).
4. **Prediction**: When spawning obstacles, the engine queries the Cortex: _"Where is the player likely to go next?"_ and places hazards accordingly.

## 🗣️ NLP & Audio Synthesis

- **Narrator**: Uses `window.speechSynthesis`. It selects a high-quality voice (e.g., "Google US English") and generates contextual lines like "Cortex adapting..." or "Predicting flight path...".
- **Procedural Music**: To minimize file size, the music is synthesized in real-time using `AudioContext`. It generates kicks, snares, and synth leads based on current game zones.

## ⚡ Performance Optimization

- **Geometry Pooling**: Obstacles and gems are reused from a pool rather than instantiated/destroyed.
- **Lowered Draw Calls**: Uses shared materials across all common meshes.
- **Throttled Logic**: The AI only updates its matrix on actual lane transitions.

## 🛠️ Testing Locally

Since the game uses a Service Worker and Web Speech API, it requires a local server or HTTPS.

- Use **VS Code Live Server**.
- Or run: `python -m http.server 8000`
