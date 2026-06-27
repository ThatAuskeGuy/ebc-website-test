PY        ?= python
PELICAN   ?= pelican
PELICANOPTS =

BASEDIR   = $(CURDIR)
INPUTDIR  = $(BASEDIR)/content
OUTPUTDIR = $(BASEDIR)/output
CONFFILE  = $(BASEDIR)/pelicanconf.py
PUBLISHCONF = $(BASEDIR)/publishconf.py

.PHONY: help html clean serve publish

help:
	@echo "Commands:"
	@echo "  make html     - build site locally (output/ folder)"
	@echo "  make serve    - build + serve at http://localhost:8000 with auto-reload"
	@echo "  make clean    - remove the output/ folder"
	@echo "  make publish  - build with production settings (for manual deploy)"

html:
	"$(PELICAN)" "$(INPUTDIR)" -o "$(OUTPUTDIR)" -s "$(CONFFILE)" $(PELICANOPTS)

clean:
	[ ! -d "$(OUTPUTDIR)" ] || rm -rf "$(OUTPUTDIR)"

serve:
	"$(PELICAN)" -lr "$(INPUTDIR)" -o "$(OUTPUTDIR)" -s "$(CONFFILE)" $(PELICANOPTS)

publish:
	"$(PELICAN)" "$(INPUTDIR)" -o "$(OUTPUTDIR)" -s "$(PUBLISHCONF)" $(PELICANOPTS)
