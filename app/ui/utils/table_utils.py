"""Utility functions for standardized table layouts across the application."""

from PySide6.QtWidgets import QTableWidget, QHeaderView, QWidget, QHBoxLayout, QPushButton
from PySide6.QtCore import Qt


class TableConfig:
    """Standard table configuration constants."""
    # Fixed sizes
    ACTION_COLUMN_WIDTH = 280  # Width for action buttons column
    BUTTON_HEIGHT = 32
    BUTTON_WIDTH = 70
    ROW_HEIGHT = 40
    
    # Spacing
    BUTTON_SPACING = 4
    BUTTON_MARGINS = (2, 2, 2, 2)
    
    # Style
    HEADER_STRETCH = [QHeaderView.Stretch] * 4 + [QHeaderView.ResizeToContents]


def setup_table_header(table: QTableWidget, columns: list, action_col_index: int = -1):
    """
    Set up table header with proper column sizing.
    
    Args:
        table: QTableWidget instance
        columns: List of column names
        action_col_index: Index of action column (if any), -1 means no fixed action column
    """
    table.setColumnCount(len(columns))
    table.setHorizontalHeaderLabels(columns)
    table.setSelectionBehavior(QTableWidget.SelectRows)
    table.setSelectionMode(QTableWidget.SingleSelection)
    
    header = table.horizontalHeader()
    
    if action_col_index >= 0:
        # Set fixed width for action column
        header.setSectionResizeMode(action_col_index, QHeaderView.ResizeToContents)
        table.setColumnWidth(action_col_index, TableConfig.ACTION_COLUMN_WIDTH)
        
        # Stretch other columns
        for i in range(len(columns)):
            if i != action_col_index:
                header.setSectionResizeMode(i, QHeaderView.Stretch)
    else:
        # No fixed action column - stretch all
        for i in range(len(columns)):
            header.setSectionResizeMode(i, QHeaderView.Stretch)
    
    # Set row height
    table.verticalHeader().setDefaultSectionSize(TableConfig.ROW_HEIGHT)


def create_action_widget(buttons_config: list) -> tuple:
    """
    Create a standardized action widget with buttons.
    
    Args:
        buttons_config: List of tuples (label, callback) or list of button objects
    
    Returns:
        Tuple of (widget, buttons_dict) where buttons_dict maps labels to button objects
    """
    widget = QWidget()
    layout = QHBoxLayout(widget)
    layout.setContentsMargins(*TableConfig.BUTTON_MARGINS)
    layout.setSpacing(TableConfig.BUTTON_SPACING)
    
    buttons = {}
    
    for config in buttons_config:
        if isinstance(config, tuple):
            label, callback = config
            btn = QPushButton(label)
            btn.setMaximumWidth(TableConfig.BUTTON_WIDTH)
            btn.setFixedHeight(TableConfig.BUTTON_HEIGHT)
            if callback:
                btn.clicked.connect(callback)
            layout.addWidget(btn)
            buttons[label] = btn
        else:
            # Already a button object
            config.setMaximumWidth(TableConfig.BUTTON_WIDTH)
            config.setFixedHeight(TableConfig.BUTTON_HEIGHT)
            layout.addWidget(config)
            buttons[config.text()] = config
    
    layout.addStretch()
    return widget, buttons


def configure_scrollable_content(view):
    """
    Configure a view for proper scrolling behavior.
    
    Sets maximum height and ensures content can scroll.
    """
    view.setMaximumHeight(None)  # Remove any max height restrictions
