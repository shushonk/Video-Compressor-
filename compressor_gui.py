import os
import json
from PyQt5.QtWidgets import (
    QWidget, QLabel, QPushButton, QFileDialog, QVBoxLayout, 
    QSlider, QProgressBar, QHBoxLayout, QListWidget, QCheckBox,
    QMessageBox, QGroupBox
)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont, QDragEnterEvent, QDropEvent
from compression_engine import CompressionEngine
from video_utils import get_video_metadata, estimate_output_size

SETTINGS_FILE = "settings.json"

class DragDropListWidget(QListWidget):
    filesDropped = pyqtSignal(list)
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAcceptDrops(True)
        self.setSelectionMode(QListWidget.ExtendedSelection)
        
    def dragEnterEvent(self, event: QDragEnterEvent):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()
        else:
            event.ignore()
            
    def dragMoveEvent(self, event):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()
        else:
            event.ignore()
            
    def dropEvent(self, event: QDropEvent):
        files = []
        for url in event.mimeData().urls():
            file_path = url.toLocalFile()
            if file_path.lower().endswith(('.mp4', '.avi', '.mov', '.mkv', '.wmv', '.flv')):
                files.append(file_path)
        
        if files:
            self.filesDropped.emit(files)
            event.acceptProposedAction()
        else:
            event.ignore()

class VideoCompressorApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("🎬 VideoCompressor Pro - Intel QSV Accelerated")
        self.setGeometry(200, 200, 800, 700)
        self.setStyleSheet("""
            QWidget {
                background-color: #1a1a2e;
                color: #ffffff;
                font-family: 'Segoe UI';
            }
            QPushButton {
                background-color: #4cc9f0;
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 5px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #3a86ff;
            }
            QPushButton:disabled {
                background-color: #555555;
                color: #888888;
            }
            QListWidget {
                background-color: #16213e;
                border: 2px dashed #4cc9f0;
                border-radius: 8px;
                padding: 10px;
                color: #ffffff;
            }
            QSlider::groove:horizontal {
                border: 1px solid #4cc9f0;
                height: 8px;
                background: #16213e;
                border-radius: 4px;
            }
            QSlider::handle:horizontal {
                background: #f72585;
                border: 1px solid #4cc9f0;
                width: 18px;
                margin: -5px 0;
                border-radius: 9px;
            }
            QProgressBar {
                border: 2px solid #4cc9f0;
                border-radius: 5px;
                text-align: center;
                color: white;
                background-color: #16213e;
            }
            QProgressBar::chunk {
                background-color: #f72585;
                width: 10px;
            }
            QCheckBox {
                spacing: 8px;
            }
            QCheckBox::indicator {
                width: 18px;
                height: 18px;
            }
            QCheckBox::indicator:unchecked {
                background-color: #16213e;
                border: 2px solid #4cc9f0;
                border-radius: 3px;
            }
            QCheckBox::indicator:checked {
                background-color: #f72585;
                border: 2px solid #4cc9f0;
                border-radius: 3px;
            }
        """)
        
        self.files = []
        self.compression_engine = CompressionEngine()
        self.load_settings()
        self.init_ui()
        
    def load_settings(self):
        self.settings = {
            "quality": 23,
            "watermark": False,
            "resize_720p": False,
            "output_folder": os.path.expanduser("~/Desktop/Compressed_Videos")
        }
        
        if os.path.exists(SETTINGS_FILE):
            try:
                with open(SETTINGS_FILE, 'r') as f:
                    saved_settings = json.load(f)
                    self.settings.update(saved_settings)
            except:
                pass
                
    def save_settings(self):
        try:
            with open(SETTINGS_FILE, 'w') as f:
                json.dump(self.settings, f, indent=4)
        except:
            pass

    def init_ui(self):
        layout = QVBoxLayout()
        
        # Header
        title = QLabel("🎬 VideoCompressor Pro")
        title.setFont(QFont("Arial", 24, QFont.Bold))
        title.setStyleSheet("color: #4cc9f0; margin: 20px;")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        # File Selection Section
        file_group = QGroupBox("Video Files")
        file_group.setStyleSheet("QGroupBox { font-weight: bold; color: #4cc9f0; }")
        file_layout = QVBoxLayout()
        
        self.file_list = DragDropListWidget()
        self.file_list.filesDropped.connect(self.add_dropped_files)
        file_layout.addWidget(QLabel("Drag & drop video files here or use buttons below:"))
        file_layout.addWidget(self.file_list)
        
        # File buttons
        btn_layout = QHBoxLayout()
        self.add_btn = QPushButton("📁 Add Files")
        self.add_btn.clicked.connect(self.add_files)
        btn_layout.addWidget(self.add_btn)
        
        self.remove_btn = QPushButton("🗑 Remove Selected")
        self.remove_btn.clicked.connect(self.remove_files)
        btn_layout.addWidget(self.remove_btn)
        
        self.clear_btn = QPushButton("🗑 Clear All")
        self.clear_btn.clicked.connect(self.clear_files)
        btn_layout.addWidget(self.clear_btn)
        
        file_layout.addLayout(btn_layout)
        file_group.setLayout(file_layout)
        layout.addWidget(file_group)
        
        # Compression Settings
        settings_group = QGroupBox("Compression Settings")
        settings_group.setStyleSheet("QGroupBox { font-weight: bold; color: #4cc9f0; }")
        settings_layout = QVBoxLayout()
        
        # Quality Slider
        quality_layout = QVBoxLayout()
        quality_layout.addWidget(QLabel("Compression Quality:"))
        
        self.quality_slider = QSlider(Qt.Horizontal)
        self.quality_slider.setMinimum(0)
        self.quality_slider.setMaximum(51)
        self.quality_slider.setValue(self.settings["quality"])
        self.quality_slider.valueChanged.connect(self.update_quality_label)
        quality_layout.addWidget(self.quality_slider)
        
        self.quality_label = QLabel("Quality: 23 (Good Quality & Compression)")
        quality_layout.addWidget(self.quality_label)
        settings_layout.addLayout(quality_layout)
        
        # Options
        self.watermark_cb = QCheckBox("Add Watermark (if watermark.png exists in assets folder)")
        self.watermark_cb.setChecked(self.settings["watermark"])
        settings_layout.addWidget(self.watermark_cb)
        
        self.resize_cb = QCheckBox("Resize to 720p (HD)")
        self.resize_cb.setChecked(self.settings["resize_720p"])
        settings_layout.addWidget(self.resize_cb)
        
        settings_group.setLayout(settings_layout)
        layout.addWidget(settings_group)
        
        # Output Info
        info_group = QGroupBox("Compression Information")
        info_group.setStyleSheet("QGroupBox { font-weight: bold; color: #4cc9f0; }")
        info_layout = QVBoxLayout()
        
        self.size_info = QLabel("Total selected: 0 files | Estimated output: -- MB")
        info_layout.addWidget(self.size_info)
        
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        info_layout.addWidget(self.progress_bar)
        
        self.status_label = QLabel("Ready to compress videos")
        info_layout.addWidget(self.status_label)
        
        info_group.setLayout(info_layout)
        layout.addWidget(info_group)
        
        # Action Buttons
        action_layout = QHBoxLayout()
        
        self.compress_btn = QPushButton("🚀 Start Compression")
        self.compress_btn.clicked.connect(self.start_compression)
        self.compress_btn.setStyleSheet("font-size: 16px; padding: 15px; background-color: #f72585;")
        action_layout.addWidget(self.compress_btn)
        
        layout.addLayout(action_layout)
        
        # Footer
        footer = QLabel("VideoCompressor Pro © 2023 | Intel QSV Accelerated | v2.0")
        footer.setStyleSheet("color: #666; margin-top: 20px;")
        footer.setAlignment(Qt.AlignCenter)
        layout.addWidget(footer)
        
        self.setLayout(layout)
        self.update_file_info()

    def add_dropped_files(self, files):
        for file_path in files:
            if file_path not in self.files:
                self.files.append(file_path)
                self.file_list.addItem(os.path.basename(file_path))
        self.update_file_info()

    def add_files(self):
        files, _ = QFileDialog.getOpenFileNames(
            self, 
            "Select Video Files", 
            "", 
            "Video Files (*.mp4 *.avi *.mov *.mkv *.wmv *.flv)"
        )
        for file_path in files:
            if file_path not in self.files:
                self.files.append(file_path)
                self.file_list.addItem(os.path.basename(file_path))
        self.update_file_info()

    def remove_files(self):
        for item in self.file_list.selectedItems():
            index = self.file_list.row(item)
            self.files.pop(index)
            self.file_list.takeItem(index)
        self.update_file_info()

    def clear_files(self):
        self.files.clear()
        self.file_list.clear()
        self.update_file_info()

    def update_quality_label(self, value):
        quality_descriptions = {
            0: "Lossless",
            1: "Excellent",
            15: "Very High", 
            23: "Good Quality & Compression",
            30: "Good Compression",
            40: "High Compression", 
            51: "Lowest Quality"
        }
        
        description = "Good"
        for threshold, desc in quality_descriptions.items():
            if value >= threshold:
                description = desc
                
        self.quality_label.setText(f"Quality: {value} ({description})")
        self.update_file_info()

    def update_file_info(self):
        if not self.files:
            self.size_info.setText("Total selected: 0 files | Estimated output: -- MB")
            return
            
        total_input_size = sum(os.path.getsize(f) for f in self.files) / (1024*1024)
        estimated_size = estimate_output_size(self.files, self.quality_slider.value())
        
        self.size_info.setText(
            f"Total selected: {len(self.files)} files | "
            f"Input: {total_input_size:.1f} MB | "
            f"Estimated output: {estimated_size:.1f} MB"
        )

    def start_compression(self):
        if not self.files:
            QMessageBox.warning(self, "No Files", "Please add video files first!")
            return
            
        # Save settings
        self.settings.update({
            "quality": self.quality_slider.value(),
            "watermark": self.watermark_cb.isChecked(),
            "resize_720p": self.resize_cb.isChecked()
        })
        self.save_settings()
        
        # Get output folder
        output_folder = QFileDialog.getExistingDirectory(
            self, 
            "Select Output Folder", 
            self.settings["output_folder"]
        )
        
        if not output_folder:
            return
            
        self.settings["output_folder"] = output_folder
        self.save_settings()
        
        # Start compression
        self.progress_bar.setVisible(True)
        self.status_label.setText("Starting compression...")
        self.compress_btn.setEnabled(False)
        
        try:
            self.compression_engine.start_batch_compression(
                self.files,
                output_folder,
                self.quality_slider.value(),
                self.watermark_cb.isChecked(),
                self.resize_cb.isChecked(),
                self.update_progress
            )
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Compression failed: {str(e)}")
            self.compression_finished()

    def update_progress(self, current, total, filename, percentage):
        self.progress_bar.setValue(int(percentage))
        self.status_label.setText(
            f"Compressing: {os.path.basename(filename)} "
            f"({current}/{total}) - {percentage:.1f}%"
        )
        
        if current == total:
            self.compression_finished()

    def compression_finished(self):
        self.progress_bar.setVisible(False)
        self.status_label.setText("Compression completed!")
        self.compress_btn.setEnabled(True)
        QMessageBox.information(self, "Success", "All videos compressed successfully!")