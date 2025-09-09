````markdown
# 🗂️ File Organizer

A Python script that organizes files in a given folder into subfolders by type (Images, Documents, Audio, Video, Other).  
It prevents overwriting by renaming duplicates like `file(1).pdf`, `file(2).pdf`, etc.

---

## 🚀 Usage

Run the script from terminal:

```bash
python file_organizer.py --path "C:\Users\USER\Downloads"
````

Example output:

```
Moved photo.jpg → Downloads_Images/
Moved report.pdf → Downloads_Documents/
Moved song.mp3 → Downloads_Audio/
```

---

## 📂 How It Works

* Scans the target folder you provide with `--path`.
* Detects file extensions and moves them into subfolders:

  * `*_Images/` → `.jpg`, `.jpeg`, `.png`, `.gif`, `.webp`
  * `*_Documents/` → `.pdf`, `.doc`, `.docx`, `.txt`, `.xls`, `.xlsx`
  * `*_Audio/` → `.mp3`, `.wav`, `.flac`, `.aac`, `.ogg`, `.m4a`
  * `*_Video/` → `.mp4`, `.mov`, `.avi`, `.mkv`
  * `*_Other/` → everything else
* If a file with the same name already exists in the destination, it adds a counter:
  `report.pdf` → `report(1).pdf` → `report(2).pdf` …

---

## 🛠️ Requirements

* Python 3.10+
* No external libraries (uses only `argparse`, `pathlib`, and `shutil`)

---

## ✨ Example

Before:

```
Downloads/
├── photo.jpg
├── report.pdf
├── song.mp3
├── video.mp4
├── random.xyz
```

After running:

```
Downloads/
├── Downloads_Images/
│   └── photo.jpg
├── Downloads_Documents/
│   └── report.pdf
├── Downloads_Audio/
│   └── song.mp3
├── Downloads_Video/
│   └── video.mp4
├── Downloads_Other/
│   └── random.xyz
```

