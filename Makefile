all: build test

build:
	python3 build.py

test:
	python3 -m unittest -v

# Re-download the official shortcuts, then rebuild and test against them
refresh:
	python3 build.py --refresh
	$(MAKE) all

.PHONY: all build test refresh
