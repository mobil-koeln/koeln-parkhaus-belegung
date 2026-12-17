# Parkhaus-Belegung Köln – lokale Befehle. Alles läuft über uv.
.PHONY: help setup geo collect report update watch test social health commit clean

# Editable-Installationen werden unter macOS teils als "hidden" markiert und dann ignoriert;
# mit src im Pfad läuft das Paket unabhängig davon.
export PYTHONPATH := src
UV := uv run --frozen
INTERVAL ?= 600

help: ## Diese Hilfe
	@grep -E '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | awk -F':.*## ' '{printf "  make %-9s %s\n", $$1, $$2}'

setup: ## Abhängigkeiten installieren
	uv sync --frozen

geo: ## Stadtteil-Grenzen neu vom Geoportal Köln laden
	$(UV) koeln-parkhaus geo

collect: ## Einen Abruf machen und die Historie fortschreiben
	$(UV) koeln-parkhaus collect

report: ## Statistiken, Grafiken und README neu erzeugen
	$(UV) koeln-parkhaus report

update: collect report ## Abruf und Bericht

watch: ## Alle INTERVAL Sekunden (Standard 600) abrufen, bis Strg+C
	@while true; do $(UV) koeln-parkhaus collect || true; sleep $(INTERVAL); done

social: ## Social-Preview-Bild (docs/social.png) erzeugen
	$(UV) koeln-parkhaus social

health: ## Prüfen, ob der letzte Abruf aktuelle Meldungen enthielt
	$(UV) koeln-parkhaus health

test: ## Tests
	$(UV) pytest -q

commit: ## Daten, Grafiken und README committen
	git add data README.md
	git diff --cached --quiet || git commit -m "data: update $$(TZ=Europe/Berlin date '+%Y-%m-%d %H:%M')"

clean: ## Python-Caches löschen
	rm -rf .pytest_cache **/__pycache__
