import os
import platform

# --- フォントパスの自動判定ロジック ---
def get_japanese_font_info():
    """
    Streamlit Cloud (Linux) やローカル環境 (Windows/Mac) に応じて、
    適切な日本語フォントのパスとフォント名を判定します。
    """
    system = platform.system()
    if system == "Linux":
        # Streamlit Cloud (Debian/Ubuntu) など
        font_paths = [
            "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
            "/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc",
            "/usr/share/fonts/noto-cjk/NotoSansCJK-Regular.ttc"
        ]
        for path in font_paths:
            if os.path.exists(path):
                return path, "Noto Sans CJK JP"
        return None, "Arial" # フォールバック
    elif system == "Windows":
        return "C:\\Windows\\Fonts\\meiryo.ttc", "Meiryo"
    elif system == "Darwin":  # macOS
        return "/System/Library/Fonts/Hiragino Sans W4.ttc", "Hiragino Sans"
    
    return None, "Arial"

FONT_PATH, FONT_NAME = get_japanese_font_info()
# --------------------------------------