"""
SysTrace - iOS Native Premium Theme & Styles
Apple-inspired dark & light grouped surfaces, SF-style typography,
hairline separators, squircle radii, and iOS system accent colors.
"""

# ─── Apple / iOS System Dark Palette ─────────────────────────────────────────
COLORS = {
    # Backgrounds - iOS System Grouped Dark
    "bg_darkest":     "#000000",  # OLED primary canvas
    "bg_dark":        "#121216",  # Translucent sidebar, sheets, headers
    "bg_medium":      "#2C2C2E",  # Tertiary grouped inputs, controls, pills
    "bg_light":       "#3A3A3C",  # Elevated interactive surfaces
    "bg_lighter":     "#48484A",  # Hover / active chips
    "bg_card":        "#1C1C1E",  # Secondary grouped card surface
    "bg_hover":       "#26262A",  # Card hover state

    # Accent colors - iOS System Palette
    "accent_primary":    "#0A84FF",  # iOS System Blue
    "accent_secondary":  "#64D2FF",  # iOS System Cyan
    "accent_tertiary":   "#AEAEB2",  # Secondary neutral
    "accent_blue":       "#5AC8FA",  # iOS Light Cyan
    "accent_indigo":     "#5E5CE6",  # iOS System Indigo
    "accent_purple":     "#BF5AF2",  # iOS System Purple
    "accent_orange":     "#FF9F0A",  # iOS System Orange
    "accent_green":      "#30D158",  # iOS System Green

    # Text - Apple Label Hierarchy
    "text_primary":   "#F5F5F7",  # Primary label
    "text_secondary": "#AEAEB2",  # Secondary label
    "text_muted":     "#8E8E93",  # Tertiary label / systemGray
    "text_accent":    "#0A84FF",  # Tinted label

    # Severity - iOS System Semantic Colors
    "severity_info":     "#64D2FF",  # System Cyan
    "severity_warning":  "#FF9F0A",  # System Orange
    "severity_error":    "#FF453A",  # System Red
    "severity_critical": "#FF375F",  # System Pink/Red

    # Category - iOS System Identity
    "cat_application": "#0A84FF",  # System Blue
    "cat_filesystem":  "#30D158",  # System Green
    "cat_system":      "#8E8E93",  # System Gray
    "cat_crash":       "#FF453A",  # System Red

    # Hairline Separators
    "border":         "#2C2C2E",
    "border_light":   "#3A3A3C",

    # Scrollbar
    "scrollbar_bg":     "transparent",
    "scrollbar_handle": "#48484A",
    "scrollbar_hover":  "#636366",
}

LIGHT_COLORS = {
    "bg_darkest":     "#F2F2F7",  # iOS systemGroupedBackground
    "bg_dark":        "#E5E5EA",  # Sidebar / grouped secondary
    "bg_medium":      "#E5E5EA",  # Tertiary fill
    "bg_light":       "#D1D1D6",
    "bg_lighter":     "#C7C7CC",
    "bg_card":        "#FFFFFF",  # secondarySystemGroupedBackground
    "bg_hover":       "#F5F5F9",
    "accent_primary":    "#007AFF",
    "accent_secondary":  "#32ADE6",
    "accent_tertiary":   "#636366",
    "accent_blue":       "#007AFF",
    "accent_indigo":     "#5856D6",
    "accent_purple":     "#AF52DE",
    "accent_orange":     "#FF9500",
    "accent_green":      "#34C759",
    "text_primary":   "#1C1C1E",
    "text_secondary": "#48484A",
    "text_muted":     "#8E8E93",
    "text_accent":    "#007AFF",
    "severity_info":     "#007AFF",
    "severity_warning":  "#FF9500",
    "severity_error":    "#FF3B30",
    "severity_critical": "#FF2D55",
    "cat_application": "#007AFF",
    "cat_filesystem":  "#34C759",
    "cat_system":      "#8E8E93",
    "cat_crash":       "#FF3B30",
    "border":         "#D8D8DF",
    "border_light":   "#C7C7CC",
    "scrollbar_bg":     "transparent",
    "scrollbar_handle": "#C7C7CC",
    "scrollbar_hover":  "#AEAEB2",
}

SF_FONT = "'SF Pro Display', 'SF Pro Text', 'Segoe UI Variable Display', 'Segoe UI', -apple-system, BlinkMacSystemFont, sans-serif"


def get_main_stylesheet(dark: bool = True):
    """Return the iOS-native application stylesheet."""
    c = COLORS if dark else LIGHT_COLORS
    nav_active_bg = "rgba(10, 132, 255, 0.20)" if dark else "rgba(0, 122, 255, 0.14)"
    nav_hover_bg = "rgba(255, 255, 255, 0.06)" if dark else "rgba(0, 0, 0, 0.05)"
    btn_hover_primary = "#2090FF" if dark else "#0066D6"
    btn_hover_danger = "#FF6259" if dark else "#E03127"

    return f"""
    /* ─── Global ─────────────────────────────────────────────── */
    QWidget {{
        background-color: {c['bg_darkest']};
        color: {c['text_primary']};
        font-family: {SF_FONT};
        font-size: 13px;
    }}

    /* ─── Main Window ────────────────────────────────────────── */
    QMainWindow {{
        background-color: {c['bg_darkest']};
    }}

    /* ─── Sidebar (iPadOS / macOS Translucent Chrome) ────────── */
    #sidebar {{
        background-color: {c['bg_dark']};
        border-right: 1px solid {c['border']};
        min-width: 286px;
        max-width: 286px;
    }}

    #sidebarTitle {{
        color: {c['text_primary']};
        font-size: 20px;
        font-weight: 700;
        letter-spacing: -0.3px;
        padding: 0px;
    }}

    #sidebarSubtitle {{
        color: {c['text_muted']};
        font-size: 13px;
        font-weight: 500;
        padding: 0px;
    }}

    QPushButton.nav-button {{
        background-color: transparent;
        color: {c['text_secondary']};
        border: none;
        border-radius: 14px;
        padding: 14px 18px;
        text-align: left;
        font-size: 16px;
        font-weight: 500;
        margin: 2px 14px;
    }}

    QPushButton.nav-button:hover {{
        background-color: {nav_hover_bg};
        color: {c['text_primary']};
    }}

    QPushButton.nav-button[active="true"] {{
        background-color: {nav_active_bg};
        color: {c['accent_primary']};
        border: none;
        border-radius: 14px;
        font-weight: 600;
    }}

    /* ─── Inset Grouped Cards ────────────────────────────────── */
    QFrame.card {{
        background-color: {c['bg_card']};
        border: 1px solid {c['border']};
        border-radius: 18px;
        padding: 14px;
    }}

    QFrame.stat-card {{
        background-color: {c['bg_card']};
        border: 1px solid {c['border']};
        border-radius: 18px;
        padding: 12px 16px;
    }}

    /* ─── Search Bar & Inputs ────────────────────────────────── */
    QLineEdit {{
        background-color: {c['bg_medium']};
        color: {c['text_primary']};
        border: 1px solid {c['border']};
        border-radius: 12px;
        padding: 9px 14px;
        font-size: 13px;
        selection-background-color: {c['accent_primary']};
    }}

    QLineEdit:focus {{
        border: 1px solid {c['accent_primary']};
        background-color: {c['bg_card']};
    }}

    QLineEdit::placeholder {{
        color: {c['text_muted']};
    }}

    /* ─── Pill & Grouped Buttons ─────────────────────────────── */
    QPushButton {{
        background-color: {c['bg_medium']};
        color: {c['text_primary']};
        border: 1px solid {c['border_light']};
        border-radius: 12px;
        padding: 7px 15px;
        font-weight: 500;
        font-size: 13px;
    }}

    QPushButton:hover {{
        background-color: {c['bg_light']};
        border-color: {c['border_light']};
    }}

    QPushButton:pressed {{
        background-color: {c['bg_medium']};
    }}

    QPushButton.primary {{
        background-color: {c['accent_primary']};
        color: white;
        border: none;
        border-radius: 12px;
        font-weight: 600;
    }}

    QPushButton.primary:hover {{
        background-color: {btn_hover_primary};
    }}

    QPushButton.danger {{
        background-color: rgba(255, 69, 58, 0.16);
        color: {c['severity_error']};
        border: 1px solid rgba(255, 69, 58, 0.35);
        border-radius: 12px;
        font-weight: 600;
    }}

    QPushButton.danger:hover {{
        background-color: {btn_hover_danger};
        color: white;
        border-color: transparent;
    }}

    /* ─── ComboBox ───────────────────────────────────────────── */
    QComboBox {{
        background-color: {c['bg_medium']};
        color: {c['text_primary']};
        border: 1px solid {c['border']};
        border-radius: 10px;
        padding: 7px 12px;
        min-width: 110px;
        font-size: 13px;
    }}

    QComboBox:hover {{
        border-color: {c['border_light']};
    }}

    QComboBox::drop-down {{
        border: none;
        width: 22px;
    }}

    QComboBox::down-arrow {{
        image: none;
        border: none;
    }}

    QComboBox QAbstractItemView {{
        background-color: {c['bg_card']};
        color: {c['text_primary']};
        border: 1px solid {c['border_light']};
        border-radius: 12px;
        selection-background-color: {c['accent_primary']};
        selection-color: white;
        padding: 4px;
    }}

    /* ─── Scrollbars (Subtle iOS Indicator) ──────────────────── */
    QScrollBar:vertical {{
        background-color: transparent;
        width: 6px;
        border: none;
        margin: 2px;
    }}

    QScrollBar::handle:vertical {{
        background-color: {c['scrollbar_handle']};
        border-radius: 3px;
        min-height: 28px;
    }}

    QScrollBar::handle:vertical:hover {{
        background-color: {c['scrollbar_hover']};
    }}

    QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
        height: 0px;
    }}

    QScrollBar:horizontal {{
        background-color: transparent;
        height: 6px;
        border: none;
        margin: 2px;
    }}

    QScrollBar::handle:horizontal {{
        background-color: {c['scrollbar_handle']};
        border-radius: 3px;
        min-width: 28px;
    }}

    QScrollBar::handle:horizontal:hover {{
        background-color: {c['scrollbar_hover']};
    }}

    QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {{
        width: 0px;
    }}

    /* ─── Labels ─────────────────────────────────────────────── */
    QLabel.page-title {{
        color: {c['text_primary']};
        font-size: 26px;
        font-weight: 700;
        letter-spacing: -0.4px;
    }}

    QLabel.section-title {{
        color: {c['text_primary']};
        font-size: 16px;
        font-weight: 600;
    }}

    QLabel.stat-value {{
        color: {c['text_primary']};
        font-size: 24px;
        font-weight: 700;
    }}

    QLabel.stat-label {{
        color: {c['text_muted']};
        font-size: 11px;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.6px;
    }}

    QLabel.text-muted {{
        color: {c['text_muted']};
    }}

    QLabel.text-secondary {{
        color: {c['text_secondary']};
    }}

    /* ─── Tab Widget ─────────────────────────────────────────── */
    QTabWidget::pane {{
        border: none;
        background-color: transparent;
    }}

    QTabBar::tab {{
        background-color: transparent;
        color: {c['text_muted']};
        border: none;
        border-bottom: 2px solid transparent;
        padding: 8px 16px;
        font-size: 13px;
        font-weight: 500;
    }}

    QTabBar::tab:selected {{
        color: {c['accent_primary']};
        border-bottom: 2px solid {c['accent_primary']};
        font-weight: 600;
    }}

    QTabBar::tab:hover {{
        color: {c['text_primary']};
    }}

    /* ─── CheckBox (iOS Rounded Toggle Indicator) ────────────── */
    QCheckBox {{
        color: {c['text_primary']};
        spacing: 10px;
        font-size: 13px;
    }}

    QCheckBox::indicator {{
        width: 18px;
        height: 18px;
        border-radius: 6px;
        border: 1px solid {c['border_light']};
        background-color: {c['bg_medium']};
    }}

    QCheckBox::indicator:checked {{
        background-color: {c['accent_primary']};
        border-color: {c['accent_primary']};
    }}

    /* ─── SpinBox ────────────────────────────────────────────── */
    QSpinBox {{
        background-color: {c['bg_medium']};
        color: {c['text_primary']};
        border: 1px solid {c['border']};
        border-radius: 10px;
        padding: 6px 10px;
    }}

    /* ─── DateEdit ───────────────────────────────────────────── */
    QDateEdit, QDateTimeEdit {{
        background-color: {c['bg_medium']};
        color: {c['text_primary']};
        border: 1px solid {c['border']};
        border-radius: 10px;
        padding: 6px 10px;
    }}

    QDateEdit:focus, QDateTimeEdit:focus {{
        border-color: {c['accent_primary']};
    }}

    QCalendarWidget {{
        background-color: {c['bg_card']};
    }}

    /* ─── ToolTip ────────────────────────────────────────────── */
    QToolTip {{
        background-color: {c['bg_card']};
        color: {c['text_primary']};
        border: 1px solid {c['border_light']};
        border-radius: 10px;
        padding: 6px 10px;
        font-size: 12px;
    }}

    /* ─── Status Bar ─────────────────────────────────────────── */
    QStatusBar {{
        background-color: {c['bg_dark']};
        color: {c['text_muted']};
        border-top: 1px solid {c['border']};
        font-size: 11px;
        padding: 4px 8px;
    }}

    /* ─── Group Box (iOS Inset Grouped Card) ─────────────────── */
    QGroupBox {{
        background-color: {c['bg_card']};
        border: 1px solid {c['border']};
        border-radius: 18px;
        margin-top: 18px;
        padding-top: 22px;
        font-weight: 600;
    }}

    QGroupBox::title {{
        subcontrol-origin: margin;
        subcontrol-position: top left;
        padding: 2px 10px;
        color: {c['text_muted']};
        font-size: 12px;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.6px;
    }}

    /* ─── Progress Bar ───────────────────────────────────────── */
    QProgressBar {{
        background-color: {c['bg_medium']};
        border: none;
        border-radius: 4px;
        height: 6px;
        text-align: center;
    }}

    QProgressBar::chunk {{
        background-color: {c['accent_primary']};
        border-radius: 4px;
    }}

    /* ─── Menu (Apple Popover Menu) ──────────────────────────── */
    QMenu {{
        background-color: {c['bg_card']};
        color: {c['text_primary']};
        border: 1px solid {c['border_light']};
        border-radius: 12px;
        padding: 6px;
    }}

    QMenu::item {{
        padding: 7px 18px;
        border-radius: 8px;
    }}

    QMenu::item:selected {{
        background-color: {c['accent_primary']};
        color: white;
    }}

    QMenu::separator {{
        height: 1px;
        background-color: {c['border']};
        margin: 4px 8px;
    }}
    """


def severity_badge_style(severity):
    """Get iOS pill badge style for a severity level."""
    c = COLORS
    color_map = {
        "info": c["severity_info"],
        "warning": c["severity_warning"],
        "error": c["severity_error"],
        "critical": c["severity_critical"],
    }
    color = color_map.get(severity, c["severity_info"])
    return (
        f"background-color: {color}22; color: {color}; "
        f"border: 1px solid {color}40; border-radius: 10px; "
        f"padding: 3px 10px; font-size: 11px; font-weight: 600;"
    )


def category_color(category):
    """Get the iOS system color for a category."""
    c = COLORS
    return {
        "Application": c["cat_application"],
        "FileSystem": c["cat_filesystem"],
        "System": c["cat_system"],
        "Crash": c["cat_crash"],
    }.get(category, c["text_muted"])
