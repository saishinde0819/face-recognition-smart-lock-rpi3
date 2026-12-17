# Face recognition model

The trained LBPH model and label map are generated locally by:

```bash
python scripts/train_model.py
```

Generated files:
- `models/lbph_faces.yml`
- `models/labels.json`

These are ignored by Git because they are derived from personal biometric
training images. Do not upload face images, biometric templates, or identity
data to a public repository. Use consented test images and local storage.
