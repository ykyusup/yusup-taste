.PHONY: install validate test readme package
install:
	pip install -r requirements.txt
validate:
	python scripts/validate_library.py
test:
	python -m pytest -q
readme:
	python generate_readme.py

package:
	rm -rf dist && mkdir -p dist/yusup-taste
	cp -r skill/. dist/yusup-taste/
	cd dist && zip -qr yusup-taste.skill yusup-taste && rm -rf yusup-taste
	@echo "dist/yusup-taste.skill siap"
