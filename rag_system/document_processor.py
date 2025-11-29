"""
文档处理器模块
负责加载和处理各种格式的文档文件
"""

import os
from typing import List, Dict
from PyPDF2 import PdfReader
from docx import Document
from PIL import Image
import pytesseract


class DocumentProcessor:
    """文档处理器类"""
    
    def __init__(self):
        """初始化文档处理器"""
        self.supported_formats = {'.pdf', '.txt', '.docx', '.png', '.jpg', '.jpeg'}
    
    def load_document(self, file_path: str) -> str:
        """
        根据文件扩展名加载不同格式的文档
        
        Args:
            file_path (str): 文档文件路径
            
        Returns:
            str: 提取的文档文本内容
        """
        _, ext = os.path.splitext(file_path.lower())
        
        if ext == '.pdf':
            return self._load_pdf(file_path)
        elif ext == '.txt':
            return self._load_txt(file_path)
        elif ext in ['.docx']:
            return self._load_docx(file_path)
        elif ext in ['.png', '.jpg', '.jpeg']:
            return self._load_image_text(file_path)
        else:
            raise ValueError(f"不支持的文件格式: {ext}")
    
    def _load_pdf(self, file_path: str) -> str:
        """
        加载PDF文件并提取文本
        
        Args:
            file_path (str): PDF文件路径
            
        Returns:
            str: 提取的文本内容
        """
        text = ""
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PdfReader(file)
                for page in pdf_reader.pages:
                    text += page.extract_text() + "\n"
        except Exception as e:
            print(f"读取PDF文件时出错 {file_path}: {str(e)}")
            return ""
        return text
    
    def _load_txt(self, file_path: str) -> str:
        """
        加载TXT文件
        
        Args:
            file_path (str): TXT文件路径
            
        Returns:
            str: 文件内容
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                return file.read()
        except Exception as e:
            print(f"读取TXT文件时出错 {file_path}: {str(e)}")
            return ""
    
    def _load_docx(self, file_path: str) -> str:
        """
        加载DOCX文件并提取文本
        
        Args:
            file_path (str): DOCX文件路径
            
        Returns:
            str: 提取的文本内容
        """
        try:
            doc = Document(file_path)
            text = ""
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            return text
        except Exception as e:
            print(f"读取DOCX文件时出错 {file_path}: {str(e)}")
            return ""
    
    def _load_image_text(self, file_path: str) -> str:
        """
        从图片中提取文本(OCR)
        
        Args:
            file_path (str): 图片文件路径
            
        Returns:
            str: 提取的文本内容
        """
        try:
            image = Image.open(file_path)
            text = pytesseract.image_to_string(image, lang='chi_sim+eng')
            return text
        except Exception as e:
            print(f"从图片提取文本时出错 {file_path}: {str(e)}")
            return ""


def load_all_documents(directory_path: str) -> List[Dict[str, str]]:
    """
    加载目录中的所有支持的文档
    
    Args:
        directory_path (str): 包含文档的目录路径
        
    Returns:
        List[Dict[str, str]]: 文档列表，每个元素包含文件名和内容
    """
    processor = DocumentProcessor()
    documents = []
    
    for filename in os.listdir(directory_path):
        file_path = os.path.join(directory_path, filename)
        if os.path.isfile(file_path):
            _, ext = os.path.splitext(filename.lower())
            if ext in processor.supported_formats:
                print(f"正在处理文件: {filename}")
                content = processor.load_document(file_path)
                if content.strip():
                    documents.append({
                        'filename': filename,
                        'content': content
                    })
                else:
                    print(f"警告: 未能从文件 {filename} 提取内容")
    
    return documents


if __name__ == "__main__":
    # 测试代码
    docs = load_all_documents("../file")
    for doc in docs:
        print(f"文件: {doc['filename']}")
        print(f"内容预览: {doc['content'][:100]}...")
        print("-" * 50)