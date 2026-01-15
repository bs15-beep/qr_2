import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QLineEdit, QPushButton, 
                             QScrollArea, QMessageBox, QFileDialog)
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import Qt
import qrcode
import os
from datetime import datetime


class QRCodeApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.init_ui()
        
    def init_ui(self):
        self.setWindowTitle('QR Code Generator')
        self.setGeometry(100, 100, 600, 700)
        
        # 중앙 위젯 설정
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # 메인 레이아웃
        main_layout = QVBoxLayout()
        
        # URL 입력 섹션
        input_layout = QHBoxLayout()
        url_label = QLabel('URL:')
        self.url_input = QLineEdit()
        self.url_input.setPlaceholderText('QR 코드로 변환할 URL을 입력하세요')
        self.url_input.returnPressed.connect(self.generate_qrcode)
        input_layout.addWidget(url_label)
        input_layout.addWidget(self.url_input)
        
        # 버튼 섹션
        button_layout = QHBoxLayout()
        self.generate_btn = QPushButton('QR 코드 생성')
        self.generate_btn.clicked.connect(self.generate_qrcode)
        self.save_btn = QPushButton('저장')
        self.save_btn.clicked.connect(self.save_qrcode)
        self.save_btn.setEnabled(False)
        self.clear_btn = QPushButton('초기화')
        self.clear_btn.clicked.connect(self.clear_all)
        
        button_layout.addWidget(self.generate_btn)
        button_layout.addWidget(self.save_btn)
        button_layout.addWidget(self.clear_btn)
        
        # QR 코드 표시 섹션
        self.qr_label = QLabel()
        self.qr_label.setAlignment(Qt.AlignCenter)
        self.qr_label.setMinimumSize(500, 500)
        self.qr_label.setStyleSheet('border: 1px solid #ccc; background-color: white;')
        
        # 정보 라벨
        self.info_label = QLabel('URL을 입력하고 생성 버튼을 클릭하세요.')
        self.info_label.setAlignment(Qt.AlignCenter)
        
        # 레이아웃 추가
        main_layout.addLayout(input_layout)
        main_layout.addLayout(button_layout)
        main_layout.addWidget(self.info_label)
        main_layout.addWidget(self.qr_label, 1)
        
        central_widget.setLayout(main_layout)
        
        # QR 코드 저장용 변수
        self.current_qrcode = None
        
    def generate_qrcode(self):
        url = self.url_input.text().strip()
        
        if not url:
            QMessageBox.warning(self, '입력 오류', 'URL을 입력해주세요.')
            return
        
        try:
            # QR 코드 생성
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_L,
                box_size=10,
                border=4,
            )
            qr.add_data(url)
            qr.make(fit=True)
            
            # 이미지 생성
            img = qr.make_image(fill_color="black", back_color="white")
            self.current_qrcode = img
            
            # QPixmap으로 변환하여 표시
            img.save('temp_qr.png')
            pixmap = QPixmap('temp_qr.png')
            scaled_pixmap = pixmap.scaledToWidth(450, Qt.SmoothTransformation)
            self.qr_label.setPixmap(scaled_pixmap)
            
            self.info_label.setText(f'✓ QR 코드 생성 완료: {url}')
            self.save_btn.setEnabled(True)
            
        except Exception as e:
            QMessageBox.critical(self, '오류', f'QR 코드 생성 중 오류 발생:\n{str(e)}')
    
    def save_qrcode(self):
        if self.current_qrcode is None:
            QMessageBox.warning(self, '저장 오류', '저장할 QR 코드가 없습니다.')
            return
        
        # 파일 저장 대화상자
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        default_filename = f'qrcode_{timestamp}.png'
        
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            'QR 코드 저장',
            default_filename,
            'PNG 이미지 (*.png);;JPEG 이미지 (*.jpg);;모든 파일 (*.*)'
        )
        
        if file_path:
            try:
                self.current_qrcode.save(file_path)
                QMessageBox.information(self, '저장 완료', f'QR 코드가 저장되었습니다:\n{file_path}')
            except Exception as e:
                QMessageBox.critical(self, '저장 오류', f'QR 코드 저장 중 오류 발생:\n{str(e)}')
    
    def clear_all(self):
        self.url_input.clear()
        self.qr_label.clear()
        self.info_label.setText('URL을 입력하고 생성 버튼을 클릭하세요.')
        self.current_qrcode = None
        self.save_btn.setEnabled(False)
    
    def closeEvent(self, event):
        # 임시 파일 정리
        if os.path.exists('temp_qr.png'):
            os.remove('temp_qr.png')
        event.accept()


def main():
    app = QApplication(sys.argv)
    window = QRCodeApp()
    window.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()
