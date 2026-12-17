.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1134 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1134 demo
grafico:
	./bin/ara1134 grafico assets/grafico.svg
serve:
	./bin/ara1134 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1134 grafico /tmp/ara1134-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1134-grafico-check.svg
	./bin/ara1134 demo > /dev/null
	./bin/ara1134 plan exemplo/plano.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
