# fix_null_bytes.py
import os

fixed = []
skipped = []

for root, dirs, files in os.walk('.'):
    # Virtual environment va cache papkalarini o'tkazib yuborish
    dirs[:] = [d for d in dirs if d not in ('venv', 'env', '.venv', '__pycache__', '.git')]

    for file in files:
        if file.endswith('.py'):
            filepath = os.path.join(root, file)
            try:
                with open(filepath, 'rb') as f:
                    content = f.read()

                if b'\x00' in content:
                    clean = content.replace(b'\x00', b'')
                    with open(filepath, 'wb') as f:
                        f.write(clean)
                    fixed.append(filepath)
            except Exception as e:
                skipped.append(f"{filepath}: {e}")

print(f"\n✅ Tuzatilgan fayllar ({len(fixed)}):")
for f in fixed: print(f"   {f}")

print(f"\n⚠️ O'tkazib yuborilgan ({len(skipped)}):")
for s in skipped: print(f"   {s}")

print("\nBo'ldi!")