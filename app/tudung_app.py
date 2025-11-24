import sys
import os
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout,
    QHBoxLayout, QPushButton, QLineEdit, QTabWidget
)
from PyQt6.QtCore import Qt, QUrl
from PyQt6.QtWebEngineWidgets import QWebEngineView


class TudungBrowser(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("TUDUNG Browser")
        self.setGeometry(200, 80, 1250, 780)

        # Brave matte background
        self.setStyleSheet("background-color: #1c1c1d;")

        # Load backend UI
        self.home_url = "http://localhost:5000/"

        # URL BAR
        self.url_bar = QLineEdit()
        self.url_bar.setPlaceholderText("Search or type a URL")
        self.url_bar.setStyleSheet("""
            QLineEdit {
                background: #2c2c2e;
                border: 1px solid #3a3a3c;
                color: white;
                padding: 7px 10px;
                border-radius: 8px;
                font-size: 14px;
            }
            QLineEdit:focus {
                border: 1px solid #4a90e2;
            }
        """)
        self.url_bar.returnPressed.connect(self.load_url)

        # TABS
        self.tabs = QTabWidget()
        self.tabs.setTabsClosable(True)
        self.tabs.setMovable(True)
        self.tabs.setDocumentMode(True)

        self.tabs.setStyleSheet("""
            QTabWidget::pane {
                border-top: 0px;
                background: #1c1c1d;
            }
            QTabBar::tab {
                background: #2c2c2e;
                color: white;
                padding: 8px 15px;
                margin-right: 4px;
                border-radius: 8px;
            }
            QTabBar::tab:selected {
                background: #3a3a3c;
                font-weight: bold;
            }
            QTabBar::tab:hover {
                background: #353537;
            }
        """)

        self.tabs.tabCloseRequested.connect(self.close_tab)
        self.tabs.currentChanged.connect(self.update_url_from_tab)

        # FIRST TAB
        self.add_new_tab()

        # BUTTON STYLE
        btn_style = """
            QPushButton {
                background: #2c2c2e;
                border: 1px solid #3a3a3c;
                color: white;
                padding: 5px 8px;
                border-radius: 6px;
            }
            QPushButton:hover {
                background: #38393b;
            }
        """

        # NAV BUTTONS
        back = QPushButton("◀")
        back.setStyleSheet(btn_style)
        back.clicked.connect(lambda: self.current_browser().back())

        forward = QPushButton("▶")
        forward.setStyleSheet(btn_style)
        forward.clicked.connect(lambda: self.current_browser().forward())

        reload = QPushButton("⟳")
        reload.setStyleSheet(btn_style)
        reload.clicked.connect(lambda: self.current_browser().reload())

        home = QPushButton("🏠")
        home.setStyleSheet(btn_style)
        home.clicked.connect(lambda: self.current_browser().load(QUrl(self.home_url)))

        newtab = QPushButton("＋")
        newtab.setStyleSheet(btn_style)
        newtab.clicked.connect(self.add_new_tab)

        # TOP BAR
        top = QHBoxLayout()
        top.setContentsMargins(10, 10, 10, 10)
        top.setSpacing(8)

        top.addWidget(back)
        top.addWidget(forward)
        top.addWidget(reload)
        top.addWidget(home)
        top.addWidget(newtab)
        top.addWidget(self.url_bar)

        top_widget = QWidget()
        top_widget.setStyleSheet("background: #1c1c1d;")
        top_widget.setLayout(top)

        # MAIN LAYOUT
        layout = QVBoxLayout()
        layout.addWidget(top_widget)
        layout.addWidget(self.tabs)

        container = QWidget()
        container.setStyleSheet("background: #1c1c1d;")
        container.setLayout(layout)

        self.setCentralWidget(container)

    # -----------------------------
    # TAB FUNCTIONS
    # -----------------------------

    def add_new_tab(self):
        """Create a new tab and load homepage"""
        tab = QWebEngineView()
        tab.load(QUrl(self.home_url))
        tab.urlChanged.connect(self.update_url_bar)

        index = self.tabs.addTab(tab, "New Tab")
        self.tabs.setCurrentIndex(index)

    def close_tab(self, index):
        if self.tabs.count() > 1:
            self.tabs.removeTab(index)

    def current_browser(self):
        return self.tabs.currentWidget()

    # -----------------------------
    # URL BAR FUNCTIONS
    # -----------------------------

    def load_url(self):
        url = self.url_bar.text()
        if not url.startswith("http"):
            url = "https://" + url
        self.current_browser().load(QUrl(url))

    def update_url_bar(self, url):
        url_text = url.toString()
        self.url_bar.setText(url_text)
        host = url.host()
        self.tabs.setTabText(self.tabs.currentIndex(), host if host else "Tab")

    def update_url_from_tab(self):
        browser = self.current_browser()
        if browser:
            self.url_bar.setText(browser.url().toString())


app = QApplication(sys.argv)
window = TudungBrowser()
window.show()
sys.exit(app.exec())

