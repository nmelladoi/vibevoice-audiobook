# app.py para VibeVoice en Lightning AI (rutas corregidas)
import subprocess
import sys

print("🚀 Iniciando configuración de VibeVoice en Lightning AI...")

# La raíz de tu proyecto en Lightning AI
PROJECT_ROOT = "/teamspace/studios/this_studio"

# 1. Clonar repositorio dentro de tu proyecto
print("📦 Clonando repositorio...")
subprocess.run(["git", "clone", "-q", "--depth", "1",
                "https://github.com/vibevoice-community/VibeVoice.git",
                f"{PROJECT_ROOT}/VibeVoice"])

# 2. Instalar dependencias
print("📦 Instalando dependencias (puede tomar un minuto)...")
subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-e", f"{PROJECT_ROOT}/VibeVoice"])
subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-U", "huggingface_hub"])

# 3. Instalar versiones específicas para evitar conflictos
print("📦 Ajustando versiones de librerías...")
subprocess.run([sys.executable, "-m", "pip", "install", "-q",
                "huggingface-hub==0.36.2",
                "transformers==4.51.3",
                "accelerate==1.6.0"])
subprocess.run([sys.executable, "-m", "pip", "install", "-q", "gradio"])

# 4. Descargar el modelo en una carpeta ordenada dentro de tu proyecto
print("📥 Descargando modelo VibeVoice-1.5B (esto puede tomar varios minutos)...")
from huggingface_hub import snapshot_download
snapshot_download(
    "microsoft/VibeVoice-1.5B",
    local_dir=f"{PROJECT_ROOT}/models/VibeVoice-1.5B",
    local_dir_use_symlinks=False
)
print("✅ Modelo descargado correctamente")

# 5. Lanzar la interfaz web (Gradio)
print("🎧 Iniciando WebUI de VibeVoice...")
subprocess.run([sys.executable,
                f"{PROJECT_ROOT}/VibeVoice/demo/gradio_demo.py",
                "--model_path", "microsoft/VibeVoice-1.5B",
                "--share"])
