"""Apple-inspired native glass surfaces, squircle icon badges, and dashboard cards."""
from pathlib import Path
from PySide6.QtCore import Qt, QRectF
from PySide6.QtGui import QPainter, QPixmap, QPainterPath, QColor, QLinearGradient, QRadialGradient
from PySide6.QtWidgets import QFrame, QLabel, QVBoxLayout, QHBoxLayout, QPushButton

from src.ui.theme import SF_FONT

ROOT = Path(__file__).resolve().parents[2]
SURFACE = (
    "QFrame{background:qlineargradient(x1:0,y1:0,x2:0,y2:1,stop:0 #1F1F24,stop:1 #18181C);"
    "border:1px solid #2D2D34;border-radius:26px}"
)


def surface():
    frame = QFrame()
    frame.setStyleSheet(SURFACE)
    return frame


def heading(text, size=24):
    label = QLabel(text)
    label.setStyleSheet(
        f"font-family:{SF_FONT};font-size:{size}px;font-weight:700;"
        "letter-spacing:-0.3px;color:#F5F5F7;background:transparent;border:none"
    )
    return label


class ForestHeader(QFrame):
    """iOS frosted ambient mesh banner for the Digital Wellbeing header."""

    def __init__(self):
        super().__init__()
        art_path = ROOT / "assets/forest-header.png"
        self.art = QPixmap(str(art_path)) if art_path.exists() else QPixmap()

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        rect = QRectF(self.rect()).adjusted(1, 1, -1, -1)
        path = QPainterPath()
        path.addRoundedRect(rect, 26, 26)
        p.setClipPath(path)

        # Deep obsidian glass base
        base = QLinearGradient(rect.topLeft(), rect.bottomRight())
        base.setColorAt(0.0, QColor("#1B1C24"))
        base.setColorAt(0.55, QColor("#15161C"))
        base.setColorAt(1.0, QColor("#121318"))
        p.fillPath(path, base)

        # Subtle Apple ambient mesh glows (Indigo, System Blue, System Mint)
        glow_left = QRadialGradient(rect.width() * 0.14, rect.height() * 0.25, rect.width() * 0.36)
        glow_left.setColorAt(0.0, QColor(94, 92, 230, 82))
        glow_left.setColorAt(1.0, QColor(94, 92, 230, 0))
        p.fillRect(rect, glow_left)

        glow_mid = QRadialGradient(rect.width() * 0.50, rect.height() * 0.90, rect.width() * 0.32)
        glow_mid.setColorAt(0.0, QColor(10, 132, 255, 65))
        glow_mid.setColorAt(1.0, QColor(10, 132, 255, 0))
        p.fillRect(rect, glow_mid)

        glow_right = QRadialGradient(rect.width() * 0.86, rect.height() * 0.20, rect.width() * 0.30)
        glow_right.setColorAt(0.0, QColor(48, 209, 88, 52))
        glow_right.setColorAt(1.0, QColor(48, 209, 88, 0))
        p.fillRect(rect, glow_right)

        # Subtle top glass specular highlight
        p.setClipping(False)
        p.setPen(QColor(255, 255, 255, 28))
        p.drawPath(path)
        p.end()


def symbol(label, kind, color, size=26):
    """Monochrome icon glyph with clean iOS-style geometric feel."""
    glyphs = {
        "monitor": "\ue7f4",
        "grid": "\ue80a",
        "layers": "\ue81e",
        "warning": "\ue7ba",
        "home": "\ue80f",
        "clock": "\ue823",
        "search": "\ue721",
        "settings": "\ue713",
    }
    label.setText(glyphs.get(kind, kind))
    label.setStyleSheet(
        f"font-family:'Segoe MDL2 Assets';font-size:{size}px;color:{color};"
        "background:transparent;border:none"
    )


class MetricCard(QFrame):
    """Apple Health / Screen Time style summary metric card."""

    def __init__(self, icon, title, color):
        super().__init__()
        self.setStyleSheet(SURFACE)
        self.setFixedHeight(112)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 16, 20, 14)
        layout.setSpacing(6)

        row = QHBoxLayout()
        row.setSpacing(10)

        badge_wrap = QFrame()
        badge_wrap.setFixedSize(34, 34)
        badge_wrap.setStyleSheet(
            f"background-color:{color}24;border:1px solid {color}40;border-radius:10px"
        )
        badge_layout = QHBoxLayout(badge_wrap)
        badge_layout.setContentsMargins(0, 0, 0, 0)
        badge = QLabel()
        badge.setAlignment(Qt.AlignCenter)
        symbol(badge, icon, color, 17)
        badge_layout.addWidget(badge)
        row.addWidget(badge_wrap)

        text = QLabel(title.upper())
        text.setStyleSheet(
            f"font-family:{SF_FONT};font-size:12px;font-weight:600;"
            "letter-spacing:0.5px;color:#8E8E93;background:transparent;border:none"
        )
        row.addWidget(text, 1)

        trailing = QLabel("›")
        trailing.setStyleSheet(
            f"font-family:{SF_FONT};font-size:22px;font-weight:600;color:{color};"
            "background:transparent;border:none"
        )
        row.addWidget(trailing)
        layout.addLayout(row)

        self.value_label = heading("0", 30)
        layout.addWidget(self.value_label)

    def set_value(self, value):
        self.value_label.setText(str(value))


def disclosure(layout, title, content, extra=None):
    row = QHBoxLayout()
    button = QPushButton(title)
    button.setStyleSheet(
        f"QPushButton{{font-family:{SF_FONT};font-size:20px;font-weight:700;"
        "letter-spacing:-0.2px;color:#F5F5F7;text-align:left;border:none;"
        "background:transparent;padding:8px 0}}"
    )
    button.setCursor(Qt.PointingHandCursor)
    button.setCheckable(True)
    row.addWidget(button, 1)
    if extra is not None:
        row.addWidget(extra)
    arrow = QLabel("›")
    arrow.setStyleSheet("font-size:26px;font-weight:600;color:#8E8E93;border:none;background:transparent")
    row.addWidget(arrow)
    layout.addLayout(row)
    layout.addWidget(content)
    content.hide()
    button.toggled.connect(content.setVisible)
    button.toggled.connect(lambda checked: arrow.setText("⌄" if checked else "›"))
    return button
