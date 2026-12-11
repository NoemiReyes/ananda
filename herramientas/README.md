# Herramientas

## transcribir.py — audios a texto (gratis, local)
Transcribe notas de voz (WhatsApp .ogg/.opus, .m4a, .mp3, .wav, videos) a texto en español con Whisper (faster-whisper), sin pagar ningún servicio y sin mandar el audio fuera.

```bash
pip install faster-whisper   # una vez (ffmpeg ya debe estar instalado)
python3 herramientas/transcribir.py nota1.ogg nota2.m4a
python3 herramientas/transcribir.py --modelo small nota.ogg     # más rápido
python3 herramientas/transcribir.py --salida procesos/transcripciones nota.ogg
```
- Modelo por defecto `medium` (buena precisión en español). La primera vez descarga el modelo (~1.5 GB).
- Las transcripciones para SOPs pásalas al agente `documentador-procesos`.
