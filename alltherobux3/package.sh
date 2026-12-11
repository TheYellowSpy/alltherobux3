
#!/usr/bin/env bash

set -e

mkdir -p data

echo "[1/2] Compiling source executables..."

for file in source/*.py; do
    [ -f "$file" ] || continue

    name=$(basename "$file" .py)

    echo "Compiling $name"

    pyinstaller --onefile --noconfirm --clean \
        --name "$name" \
        --distpath data \
        --workpath "build/$name" \
        "$file"
done

echo "[2/2] Building installer..."

pyinstaller --onefile --uac-admin --windowed --noconfirm \
    --add-data "data:data" \
    --icon=alltherobuxicon.ico \
    alltherobux3installer.py

echo
echo "Build complete!"
