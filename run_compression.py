from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QProgressBar, QTextEdit, QPushButton
from PyQt5.QtCore import Qt, QThread, pyqtSignal
import subprocess

class CompressionWorker(QThread):
    progress_update = pyqtSignal(str, int)
    finished = pyqtSignal(bool)
    
    def __init__(self, command, total_frames):
        super().__init__()
        self.command = command
        self.total_frames = total_frames
        
    def run(self):
        try:
            process = subprocess.Popen(
                self.command,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                universal_newlines=True,
                bufsize=1
            )
            
            for line in process.stdout:
                if "frame=" in line:
                    try:
                        parts = line.split()
                        frame_index = parts.index("frame=")
                        frame_num = int(parts[frame_index + 1])
                        progress = int((frame_num / self.total_frames) * 100)
                        self.progress_update.emit(line.strip(), progress)
                    except:
                        pass
            
            process.wait()
            self.finished.emit(True)
            
        except Exception as e:
            self.progress_update.emit(f"Error: {str(e)}", 0)
            self.finished.emit(False)

class CompressionProgressWindow(QWidget):
    def __init__(self, command, total_frames, duration):
        super().__init__()
        self.command = command
        self.total_frames = total_frames
        self.duration = duration
        self.init_ui()
        
    def init_ui(self):
        self.setWindowTitle("Compressing Video...")
        self.setGeometry(300, 300, 600, 400)
        
        layout = QVBoxLayout()
        
        self.status_label = QLabel("Starting compression...")
        layout.addWidget(self.status_label)
        
        self.progress_bar = QProgressBar()
        layout.addWidget(self.progress_bar)
        
        self.log_output = QTextEdit()
        self.log_output.setReadOnly(True)
        layout.addWidget(self.log_output)
        
        self.cancel_btn = QPushButton("Cancel")
        self.cancel_btn.clicked.connect(self.close)
        layout.addWidget(self.cancel_btn)
        
        self.setLayout(layout)
        
        self.start_compression()
    
    def start_compression(self):
        self.worker = CompressionWorker(self.command, self.total_frames)
        self.worker.progress_update.connect(self.update_progress)
        self.worker.finished.connect(self.compression_finished)
        self.worker.start()
    
    def update_progress(self, log_line, progress):
        self.log_output.append(log_line)
        self.progress_bar.setValue(progress)
        
        if "frame=" in log_line:
            try:
                frame_num = int(log_line.split("frame=")[1].split()[0])
                self.status_label.setText(
                    f"Frame {frame_num} of {self.total_frames} | "
                    f"Progress: {progress}%"
                )
            except:
                pass
    
    def compression_finished(self, success):
        if success:
            self.status_label.setText("Compression completed successfully!")
            self.log_output.append("=== COMPRESSION COMPLETED ===")
        else:
            self.status_label.setText("Compression failed!")
            self.log_output.append("=== COMPRESSION FAILED ===")
        
        self.cancel_btn.setText("Close")