LATEXMK ?= latexmk

.PHONY: all clean
all:
	$(LATEXMK) -pdf -interaction=nonstopmode -halt-on-error -file-line-error main.tex

clean:
	$(LATEXMK) -C
	rm -f main.run.xml
