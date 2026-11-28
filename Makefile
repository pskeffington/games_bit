PYTHON ?= python3
CA65 ?= ca65
LD65 ?= ld65
BUILD := build
ROM := $(BUILD)/nes_starter.nes
VARIANTS := $(BUILD)/nes_collect.nes $(BUILD)/nes_chase.nes $(BUILD)/nes_survival.nes
SRC := src/nes/main.s src/nes/engine/rules.inc

.PHONY: all clean test check
all: $(ROM) $(VARIANTS) check

$(BUILD):
	mkdir -p $(BUILD)

$(BUILD)/starter.chr: tools/make_chr.py | $(BUILD)
	$(PYTHON) tools/make_chr.py $@

$(BUILD)/main.o: $(SRC) $(BUILD)/starter.chr | $(BUILD)
	$(CA65) -g -D GAME_MODE=0 -o $@ src/nes/main.s

$(BUILD)/collect.o: $(SRC) $(BUILD)/starter.chr | $(BUILD)
	$(CA65) -g -D GAME_MODE=0 -o $@ src/nes/main.s

$(BUILD)/chase.o: $(SRC) $(BUILD)/starter.chr | $(BUILD)
	$(CA65) -g -D GAME_MODE=1 -o $@ src/nes/main.s

$(BUILD)/survival.o: $(SRC) $(BUILD)/starter.chr | $(BUILD)
	$(CA65) -g -D GAME_MODE=2 -o $@ src/nes/main.s

$(ROM): $(BUILD)/main.o src/nes/nrom.cfg
	$(LD65) -C src/nes/nrom.cfg -m $(BUILD)/nes_starter.map -o $@ $(BUILD)/main.o

$(BUILD)/nes_collect.nes: $(BUILD)/collect.o src/nes/nrom.cfg
	$(LD65) -C src/nes/nrom.cfg -m $(BUILD)/nes_collect.map -o $@ $<

$(BUILD)/nes_chase.nes: $(BUILD)/chase.o src/nes/nrom.cfg
	$(LD65) -C src/nes/nrom.cfg -m $(BUILD)/nes_chase.map -o $@ $<

$(BUILD)/nes_survival.nes: $(BUILD)/survival.o src/nes/nrom.cfg
	$(LD65) -C src/nes/nrom.cfg -m $(BUILD)/nes_survival.map -o $@ $<

check: $(ROM) $(VARIANTS)
	$(PYTHON) tools/check_rom.py $(ROM)
	$(PYTHON) tools/check_rom.py $(BUILD)/nes_collect.nes
	$(PYTHON) tools/check_rom.py $(BUILD)/nes_chase.nes
	$(PYTHON) tools/check_rom.py $(BUILD)/nes_survival.nes
	$(PYTHON) tools/check_variants.py $(ROM) $(VARIANTS)

test:
	$(PYTHON) -m unittest discover -s tests -v

clean:
	rm -rf $(BUILD)
