"""Sinhala-first desktop launcher for PyJHora."""
import sys
from PyQt6.QtGui import QFont, QFontDatabase
from PyQt6.QtWidgets import QApplication, QGroupBox, QTableWidget
from jhora.ui.classic_app import AstrosoftMainWindow

SHELL_TRANSLATIONS = {
    "File": "ගොනුව", "Edit": "සංස්කරණය", "View": "දර්ශනය", "Charts": "ජන්ම පත්‍ර",
    "Calculations": "ගණනය", "Dasha": "දශා", "Panchangam": "පංචාංග", "Reports": "වාර්තා",
    "Tools": "මෙවලම්", "Settings": "සැකසුම්", "Help": "උදව්", "Language": "භාෂාව",
    "Birth Details": "උපන් විස්තර", "Horoscope Views": "ජන්ම පත්‍ර දර්ශන",
    "Planetary Positions": "ග්‍රහ පිහිටීම්", "Selected Chart": "තෝරාගත් පත්‍රය",
    "Name": "නම", "Date": "දිනය", "Time": "වේලාව", "Place": "ස්ථානය",
    "Latitude": "අක්ෂාංශ", "Longitude": "දේශාංශ", "Time zone": "වේලා කලාපය",
    "Planet": "ග්‍රහය", "House": "භාවය", "Sign / Position": "රාශිය / පිහිටීම",
    "New Horoscope": "නව ජන්ම පත්‍රය", "Open Horoscope...": "ජන්ම පත්‍රයක් විවෘත කරන්න...",
    "Save Horoscope": "ජන්ම පත්‍රය සුරකින්න", "Exit": "පිටවීම",
    "Compute Horoscope": "ජන්ම පත්‍රය ගණනය කරන්න", "Close Horoscope": "ජන්ම පත්‍රය වසන්න",
    "Refresh View": "දර්ශනය යාවත්කාලීන කරන්න", "Options...": "විකල්ප...",
    "Application Settings...": "යෙදුම් සැකසුම්...", "About ASTROSOFT": "ASTROSOFT ගැන",
    "South Indian": "දකුණු ඉන්දීය", "North Indian": "උතුරු ඉන්දීය",
    "East Indian": "නැගෙනහිර ඉන්දීය", "Divisional Charts": "වර්ග පත්‍ර",
    "D1 Rasi": "D1 රාශි", "D9 Navamsa": "D9 නවාංශ", "Dasha Periods": "දශා කාල",
}
def _font():
    families = set(QFontDatabase().families())
    for family in ("Noto Sans Sinhala", "Iskoola Pota", "Nirmala UI", "Segoe UI"):
        if family in families:
            return QFont(family, 10)
    return QFont("Segoe UI", 10)
def _si(text):
    return SHELL_TRANSLATIONS.get(text.replace("&", ""), text)
def _apply_theme(app):
    app.setStyle("Fusion")
    app.setFont(_font())
    app.setStyleSheet("""
        QMainWindow { background: #f4f7fb; }
        QMenuBar { background: #0b1f3a; color: #ffffff; padding: 5px 8px; }
        QMenuBar::item { padding: 6px 10px; background: transparent; }
        QMenuBar::item:selected, QMenu::item:selected { background: #1e63b5; }
        QMenu { background: #ffffff; color: #14213d; border: 1px solid #cbd5e1; }
        QToolBar { background: #ffffff; border: 0; spacing: 5px; padding: 6px; }
        QGroupBox { font-weight: 700; color: #0b1f3a; border: 1px solid #cbd5e1;
                    border-radius: 8px; margin-top: 12px; padding: 10px; }
        QGroupBox::title { subcontrol-origin: margin; left: 12px; padding: 0 5px; }
        QTreeWidget, QTableWidget, QTabWidget::pane { background: #ffffff; border: 1px solid #dbe3ee; }
        QHeaderView::section { background: #e7eef8; color: #0b1f3a; padding: 6px; font-weight: 700; }
        QTabBar::tab { padding: 8px 14px; color: #334155; }
        QTabBar::tab:selected { color: #0b1f3a; border-bottom: 3px solid #e59f16; font-weight: 700; }
        QStatusBar { background: #0b1f3a; color: #ffffff; }
    """)
class SinhalaAstrosoftWindow(AstrosoftMainWindow):
    def __init__(self, parent=None):
        super().__init__(language="Sinhala", parent=parent)
        self.setWindowTitle("සිංහල ජ්‍යෝතිෂ මෘදුකාංගය | PyJHora")
        self.setObjectName("SinhalaAstrosoftWindow")
        self._translate_shell()
        self._settings.setValue("language", "Sinhala")
    def _translate_shell(self):
        for menu in self.menuBar().findChildren(type(self.file_menu)):
            raw = menu.title().replace("&", "")
            menu.setTitle(_si(raw))
        for action in self.findChildren(type(self.new_action)):
            raw = action.text().replace("&", "")
            action.setText(_si(raw))
        for group in self.findChildren(QGroupBox):
            group.setTitle(_si(group.title()))
        for table in self.findChildren(QTableWidget):
            headers = []
            for i in range(table.columnCount()):
                item = table.horizontalHeaderItem(i)
                headers.append(_si(item.text()) if item else "")
            if headers:
                table.setHorizontalHeaderLabels(headers)
def main():
    app = QApplication.instance() or QApplication(sys.argv)
    app.setApplicationName("PyJHora Sinhala")
    app.setOrganizationName("Net Plus Software")
    _apply_theme(app)
    window = SinhalaAstrosoftWindow()
    window.show()
    return app.exec()
if __name__ == "__main__":
    sys.exit(main())
