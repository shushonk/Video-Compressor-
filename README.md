# Video-Compressor

# 🎬 VideoCompressor Pro - Intel QSV Accelerated

![Version](https://img.shields.io/badge/version-2.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.8+-green.svg)
![FFmpeg](https://img.shields.io/badge/FFmpeg-QSV%20Enabled-orange.svg)

A professional-grade video compression application with Intel Quick Sync Video (QSV) hardware acceleration, featuring a modern PyQt5 interface and batch processing capabilities.

## ✨ Features

### 🚀 Core Compression
- **Intel QSV Hardware Acceleration** - 5-10x faster compression using GPU
- **Batch Processing** - Compress multiple videos simultaneously
- **Smart Quality Control** - Adjustable compression levels from Lossless to High Compression
- **Universal Compatibility** - H.264 encoding for maximum playback support

### 🎨 User Experience
- **Modern Dark UI** - Professional PyQt5 interface with drag & drop
- **Real-time Progress** - Live progress bars with ETA and file tracking
- **File Size Prediction** - Estimate output size before compression
- **Settings Persistence** - Remember user preferences between sessions

### 🛠 Advanced Features
- **Video Resizing** - Optional resize to 720p for smaller file sizes
- **Watermark Support** - Add custom watermarks during compression
- **GPU Monitoring** - Track system resources and temperature
- **Format Support** - MP4, AVI, MOV, MKV, WMV, FLV and more

## 📸 Screenshots

*Modern dark interface with drag & drop functionality*
*Real-time compression progress with detailed statistics*
*Batch processing queue management*

## 🛠 Installation

### Prerequisites

1. **Python 3.8 or higher**
2. **FFmpeg with Intel QSV support**
3. **Intel CPU with integrated graphics (for QSV acceleration)**

### Step 1: Install Python Dependencies

```bash
pip install PyQt5 psutil tkinterdnd2 pillow opencv-python
```

### Step 2: Install FFmpeg with QSV Support

#### Windows:
```bash
# Using chocolatey
choco install ffmpeg

# Or download from https://www.gyan.dev/ffmpeg/builds/
```

#### macOS:
```bash
# Using homebrew
brew install ffmpeg --with-ffplay
```

#### Linux (Ubuntu/Debian):
```bash
sudo apt update
sudo apt install ffmpeg
```

### Step 3: Verify Installation

Run the built-in FFmpeg tester:
```bash
python test_ffmpeg.py
```

## 🚀 Quick Start

1. **Launch the application:**
   ```bash
   python main.py
   ```

2. **Add video files:**
   - Drag & drop files into the application window
   - Or click "Add Files" to browse

3. **Adjust settings:**
   - Use the quality slider (0=Lossless to 51=Maximum Compression)
   - Enable watermark if desired
   - Choose resize option if needed

4. **Start compression:**
   - Click "Start Compression"
   - Select output folder
   - Monitor real-time progress

## ⚙️ Configuration

### Quality Settings Guide

| Quality Value | Description | Use Case |
|---------------|-------------|----------|
| 0-10 | Lossless to Excellent | Professional editing, archival |
| 11-20 | Very High Quality | Streaming, high-quality storage |
| 21-30 | Good Balance | General use, social media |
| 31-40 | High Compression | File sharing, backups |
| 41-51 | Maximum Compression | Quick transfers, temporary files |

### Supported Input Formats
- **Video**: MP4, AVI, MOV, MKV, WMV, FLV, WebM
- **Audio**: All major formats (copied or converted to AAC)

### Output Specifications
- **Container**: MP4 (universal compatibility)
- **Video Codec**: H.264 (QSV accelerated) or libx264 (software)
- **Audio Codec**: AAC, 128kbps
- **Pixel Format**: yuv420p (maximum compatibility)

## 🏗 Project Structure

```
VideoCompressor_Pro/
│
├── main.py                    # Application entry point
├── compressor_gui.py          # Main PyQt5 interface
├── compression_engine.py      # QSV compression logic
├── video_utils.py             # Utilities & metadata handling
├── run_compression.py         # Progress window implementation
├── test_ffmpeg.py            # FFmpeg installation tester
├── simple_compress.py        # Basic compression utility
├── settings.json             # User preferences storage
└── assets/
    └── watermark.png         # Optional watermark image
```

## 🔧 Technical Details

### Compression Engine
- **Primary**: Intel QSV H.264 encoding
- **Fallback**: Software libx264 encoding
- **Quality Control**: CRF (Constant Rate Factor)
- **Hardware Acceleration**: Intel Quick Sync Video

### Performance Metrics
- **Speed**: 2-8x faster than software encoding
- **Quality**: Visually lossless at recommended settings
- **Compression Ratio**: 40-80% size reduction typical

## 🐛 Troubleshooting

### Common Issues

**"Can't open compressed video"**
- Solution: Use H.264 codec instead of HEVC
- Update your `compression_engine.py` with the fixed version

**"FFmpeg not found"**
- Solution: Install FFmpeg and ensure it's in system PATH
- Verify with `ffmpeg -version` in command prompt

**"Intel QSV not available"**
- Solution: Use software fallback (automatically handled)
- Check CPU supports Intel Quick Sync Video

**"Batch processing too slow"**
- Solution: Reduce number of simultaneous processes
- Close other GPU-intensive applications

### Debug Mode

Enable verbose logging by setting environment variable:
```bash
set VIDEO_COMPRESSOR_DEBUG=1
python main.py
```

## 📊 Performance Tips

1. **For best speed**: Use Intel QSV with quality 23-30
2. **For smallest size**: Use software encoding with quality 35-40
3. **For batch processing**: Limit to 2-3 simultaneous files on older hardware
4. **System resources**: Close other video applications during compression

## 🔄 Updates

### Version 2.0 Highlights
- ✅ Fixed video playback compatibility issues
- ✅ Enhanced error handling and user feedback
- ✅ Improved progress tracking and ETA
- ✅ Better file size prediction algorithms
- ✅ Additional compatibility options

## 🤝 Contributing

We welcome contributions! Please see our contributing guidelines for:
- Bug reports
- Feature requests
- Code contributions
- Documentation improvements

### Development Setup
```bash
git clone https://github.com/yourusername/VideoCompressor-Pro.git
cd VideoCompressor-Pro
pip install -r requirements.txt
python main.py
```

## 📄 License

MIT License - see LICENSE file for details.

## 🙏 Acknowledgments

- **FFmpeg** team for the incredible multimedia framework
- **Intel** for Quick Sync Video technology
- **PyQt** community for the excellent GUI framework


## 🎯 Pro Tips

1. **For social media**: Use quality 25-28 with 720p resize
2. **For archival**: Use quality 15-18 with original resolution
3. **For quick sharing**: Use quality 35 with 720p resize
4. **Always test**: Compress a short clip first to verify settings

---

**Ready to compress?** Run `python main.py` and experience professional-grade video compression! 🚀
