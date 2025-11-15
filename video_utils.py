import subprocess
import json
import os

def get_video_metadata(video_path):
    """Extract video metadata using ffprobe"""
    try:
        cmd = [
            "ffprobe", "-v", "quiet",
            "-print_format", "json",
            "-show_format",
            "-show_streams",
            video_path
        ]
        
        result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        return json.loads(result.stdout)
    except:
        return None

def estimate_output_size(files, quality):
    """Estimate total output size based on quality setting"""
    total_size_mb = 0
    
    for file_path in files:
        try:
            input_size_mb = os.path.getsize(file_path) / (1024 * 1024)
            
            # Compression ratio estimation based on quality setting
            if quality <= 10:
                ratio = 0.8  # Near lossless
            elif quality <= 20:
                ratio = 0.5  # High quality
            elif quality <= 30:
                ratio = 0.3  # Good balance
            elif quality <= 40:
                ratio = 0.15  # High compression
            else:
                ratio = 0.08  # Very high compression
                
            estimated_size = input_size_mb * ratio
            total_size_mb += estimated_size
            
        except:
            # Fallback estimation
            total_size_mb += 10  # Assume 10MB per file
    
    return total_size_mb

def check_intel_qsv_available():
    """Check if Intel QSV is available in FFmpeg"""
    try:
        result = subprocess.run(
            ["ffmpeg", "-hide_banner", "-hwaccels"], 
            stdout=subprocess.PIPE, 
            stderr=subprocess.PIPE, 
            text=True
        )
        return "qsv" in result.stdout.lower()
    except:
        return False