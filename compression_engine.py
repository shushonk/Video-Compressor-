import subprocess
import os
import threading
from PyQt5.QtCore import QObject, pyqtSignal

class CompressionEngine(QObject):
    progress_updated = pyqtSignal(int, int, str, float)  # current, total, filename, percentage
    
    def __init__(self):
        super().__init__()
        
    def build_ffmpeg_command(self, input_file, output_file, quality, add_watermark, resize_720p):
        cmd = [
            "ffmpeg",
            "-y",  # Overwrite output files
            "-hwaccel", "qsv",  # Intel Quick Sync Video acceleration
            "-i", input_file,
            "-c:v", "hevc_qsv",  # H.265/HEVC encoding via QSV
            "-global_quality", str(quality),
            "-preset", "medium",
            "-look_ahead", "1",
        ]
        
        # Add watermark if requested and exists
        if add_watermark and os.path.exists("assets/watermark.png"):
            cmd += [
                "-i", "assets/watermark.png",
                "-filter_complex", "overlay=10:10"
            ]
        elif resize_720p:
            cmd += ["-vf", "scale=-1:720"]
            
        # Copy audio stream
        cmd += ["-c:a", "copy", output_file]
        
        return cmd
    
    def compress_single_video(self, input_file, output_folder, quality, add_watermark, resize_720p, 
                            file_index, total_files, progress_callback):
        try:
            filename = os.path.basename(input_file)
            name, ext = os.path.splitext(filename)
            output_file = os.path.join(output_folder, f"{name}_compressed{ext}")
            
            cmd = self.build_ffmpeg_command(input_file, output_file, quality, add_watermark, resize_720p)
            
            # Run FFmpeg
            process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                universal_newlines=True,
                bufsize=1
            )
            
            # Monitor progress
            for line in process.stdout:
                if "frame=" in line:
                    # Simple progress estimation
                    progress = (file_index - 1) * 100 + min(100, (file_index * 100 / total_files))
                    progress_callback(file_index, total_files, input_file, progress)
            
            process.wait()
            
            # Mark this file as complete
            progress_callback(file_index, total_files, input_file, (file_index * 100 / total_files))
            
        except Exception as e:
            print(f"Error compressing {input_file}: {str(e)}")
            progress_callback(file_index, total_files, input_file, -1)  # Error indicator
    
    def start_batch_compression(self, files, output_folder, quality, add_watermark, resize_720p, progress_callback):
        def run_compression():
            total_files = len(files)
            
            for i, file_path in enumerate(files, 1):
                self.compress_single_video(
                    file_path, output_folder, quality, add_watermark, resize_720p,
                    i, total_files, progress_callback
                )
        
        # Run in separate thread to avoid blocking UI
        thread = threading.Thread(target=run_compression, daemon=True)
        thread.start()