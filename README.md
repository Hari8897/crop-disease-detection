# Crop Lens

Mobile-friendly leaf screening using the pretrained PlantVillage MobileNetV2 classifier. Scans are sent to your own server for inference. The model supports its trained crop and disease classes only.

## Run locally

Install Python 3.11, then in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app:app --host 0.0.0.0 --port 8000
```

Open http://localhost:8000. The first scan downloads model weights from Hugging Face and requires internet access. Subsequent scans use the cached model. CPU inference is supported.

## Phone camera

Deploy this app behind HTTPS on a reachable server, then open its HTTPS address on your phone and grant camera permission. Browser camera access requires a secure context. A plain LAN HTTP address may allow photo upload but usually blocks live camera access. The photo picker also offers camera capture on supported phones.

## Limitations

This is a screening aid. Field images may differ substantially from training images. Unsupported crops and abiotic stresses can produce confident incorrect predictions. Nutrient deficiencies cannot be reliably inferred by this disease classifier. Obtain soil and tissue tests before choosing fertilizer and application rates. Confirm disease and local treatment options with an agricultural extension specialist.

Model: https://huggingface.co/neghani/plantvillage-mobilenetv2
