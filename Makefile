PYTHON ?= python3
CA65 ?= ca65
LD65 ?= ld65
BUILD := build
ROM := $(BUILD)/nes_starter.nes

.PHONY: all clean test check
all: $(ROM) check

$(BUILD):
	mkdir -p $(BUILD)

$(BUILD)/starter.chr: tools/make_chr.py | $(BUILD)
	$(PYTHON) tools/make_chr.py $@

$(BUILD)/main.o: src/nes/main.s $(BUILD)/starter.chr | $(BUILD)
	$(CA65) -g -o $@ src/nes/main.s

$(ROM): $(BUILD)/main.o src/nes/nrom.cfg
	$(LD65) -C src/nes/nrom.cfg -m $(BUILD)/nes_starter.map -o $@ $(BUILD)/main.o

check: $(ROM)
	$(PYTHON) tools/check_rom.py $(ROM)

test:
	$(PYTHON) -m unittest discover -s tests -v

clean:
	rm -rf $(BUILD)
