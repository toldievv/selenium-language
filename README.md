# Selenium language tests
Stepik coursework: test the add-to-basket button in different languages.

Install dependencies (Python and Google Chrome required):
```bash
pip install -r requirements.txt
pytest --language=es test_items.py
pytest --language=fr test_items.py
```
For visual French verification, add `import time` and `time.sleep(30)` after browser.get in test_items.py, then check the button says "Ajouter au panier".
