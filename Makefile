.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1914 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1914 demo
grafico:
	./bin/ara1914 grafico assets/grafico.svg
serve:
	./bin/ara1914 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1914 grafico /tmp/ara1914-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1914-grafico-check.svg
	./bin/ara1914 demo > /dev/null
	./bin/ara1914 herbs exemplo/herbs.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
