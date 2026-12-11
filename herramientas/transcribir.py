#!/usr/bin/env python3
"""Transcribe audios (WhatsApp .ogg/.opus, .m4a, .mp3, .wav, video...) a texto en español.
Gratis y local: usa faster-whisper (no manda el audio a ningún servicio).

Uso:
  python3 herramientas/transcribir.py audio1.ogg [audio2.m4a ...]
  python3 herramientas/transcribir.py --modelo small audio.ogg   # más rápido, menos preciso
Salida: un .txt junto a cada audio (o en --salida CARPETA).
Requiere: pip install faster-whisper  (y ffmpeg)
"""
import argparse, pathlib, subprocess, time
import numpy as np
from faster_whisper import WhisperModel

p = argparse.ArgumentParser()
p.add_argument("audios", nargs="+")
p.add_argument("--modelo", default="medium", help="small | medium (default) | large-v3")
p.add_argument("--idioma", default="es")
p.add_argument("--salida", default=None, help="carpeta para los .txt")
a = p.parse_args()

def cargar_audio(ruta):
    # ffmpeg decodifica cualquier formato (ogg/opus de WhatsApp, m4a, mp3, mp4...) a 16 kHz mono
    raw = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", str(ruta),
                          "-f", "s16le", "-ac", "1", "-ar", "16000", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0

modelo = WhisperModel(a.modelo, device="cpu", compute_type="int8")
for ruta in a.audios:
    ruta = pathlib.Path(ruta)
    t0 = time.time()
    segs, info = modelo.transcribe(cargar_audio(ruta), language=a.idioma, vad_filter=True,
        initial_prompt="Ananda Velas, velas de soya, parafina, Cricut, Mercado Libre, TikTok Shop, mayoreo.")
    texto = "\n".join(s.text.strip() for s in segs)
    dest = pathlib.Path(a.salida) if a.salida else ruta.parent
    dest.mkdir(parents=True, exist_ok=True)
    out = dest / (ruta.stem + ".txt")
    out.write_text(texto + "\n", encoding="utf-8")
    print(f"✔ {ruta.name} ({info.duration:.0f}s audio, {time.time()-t0:.0f}s) → {out}")
