from data_layer.database import create_tables
from ui_layer.cli import run

if __name__ == "__main__":
    create_tables()
    run()
