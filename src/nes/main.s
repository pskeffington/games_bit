; Minimal original NES NROM starter. CPU core: 2A03 (6502-compatible).
; See research IDs NES-001 through NES-011; visibility must be emulator verified.
.setcpu "6502"
.ifndef GAME_MODE
GAME_MODE = 0
.endif
.if (GAME_MODE < 0) .or (GAME_MODE > 2)
.error "GAME_MODE must be 0 (collect), 1 (chase), or 2 (survival)"
.endif

PPUCTRL   = $2000
PPUMASK   = $2001
PPUSTATUS = $2002
OAMADDR   = $2003
PPUADDR   = $2006
PPUDATA   = $2007
PPUSCROLL = $2005
OAMDMA    = $4014
PAD1      = $4016

.segment "HEADER"
.byte $4E,$45,$53,$1A       ; iNES
.byte $02,$01               ; 32 KiB PRG, 8 KiB CHR
.byte $00,$00               ; mapper 0, horizontal mirroring
.res 8,$00

.segment "ZEROPAGE"
frame_ready: .res 1
buttons:     .res 1
player_x:    .res 1
player_y:    .res 1
score:       .res 1
target_x:    .res 1
target_y:    .res 1
tick_divider: .res 1
hazard_tick:  .res 1
target_dir:   .res 1
lives:        .res 1
game_over:    .res 1
hit_cooldown: .res 1
oam_ready:   .res 1    ; main owns $0200 shadow until committed
frame_serial: .res 1  ; increments each NMI; used for frame pacing
last_frame:   .res 1  ; last frame consumed by main
run_state:    .res 1  ; 0 PLAY, 1 PAUSED, 2 GAME OVER
old_buttons:  .res 1  ; previous sampled controller state

.segment "RODATA"
palette:
.byte $0F,$00,$10,$20,$0F,$00,$10,$20
.byte $0F,$00,$10,$20,$0F,$00,$10,$20
.byte $0F,$30,$21,$11,$0F,$30,$21,$11
.byte $0F,$30,$21,$11,$0F,$30,$21,$11

.segment "RODATA"
target_x_positions: .byte 48,192,80,168,120,216,32,152,224,104
target_y_positions: .byte 80,160,192,48,120,208,152,88,184,56

.segment "CODE"
reset:
    sei
    cld
    ldx #$40
    stx $4017              ; disable APU frame IRQ
    ldx #$FF
    txs
    inx                    ; X = 0
    stx PPUCTRL
    stx PPUMASK
    stx $4010              ; disable DMC IRQ
    stx $4015              ; disable all APU channels (no DPCM)
    bit PPUSTATUS
@vblank1:
    bit PPUSTATUS
    bpl @vblank1
@vblank2:
    bit PPUSTATUS
    bpl @vblank2

    ; Hide all 64 sprites in the 256-byte OAM DMA shadow.
    ldx #0
    lda #$FF
@clear_oam:
    sta $0200,x
    inx
    bne @clear_oam

    lda #0
    sta frame_ready
    lda #$80
    sta player_x
    lda #$70
    sta player_y
    lda #0
    sta score
    sta tick_divider
    sta hazard_tick
    sta game_over
    sta hit_cooldown
    sta oam_ready
    sta frame_serial
    sta last_frame
    sta run_state
    sta old_buttons
    lda #1
    sta target_dir
    lda #3
    sta lives
    ldx #0
    jsr place_target
    lda player_y
    sec
    sbc #1                 ; sprite Y in OAM is top position minus 1
    sta $0200
    lda #1
    sta $0201              ; generated original CHR tile 1
    lda #0
    sta $0202              ; palette 0, no flip
    lda player_x
    sta $0203
    ; Second sprite is the collectible target (tile 2).
    lda target_y
    sec
    sbc #1
    sta $0204
    lda #2
    sta $0205
    lda #0
    sta $0206
    lda target_x
    sta $0207
    ; Third sprite is the score digit (tile 3 = 0) at top-left.
    lda #15
    sta $0208
    lda #3
    sta $0209
    lda #0
    sta $020A
    lda #16
    sta $020B

    ; Upload palette with rendering disabled.
    bit PPUSTATUS
    lda #$3F
    sta PPUADDR
    lda #0
    sta PPUADDR
    ldx #0
@copy_palette:
    lda palette,x
    sta PPUDATA
    inx
    cpx #32
    bne @copy_palette

    ; VRAM address writes change the internal scroll latch. Set explicit (0,0).
    bit PPUSTATUS
    lda #0
    sta PPUSCROLL
    sta PPUSCROLL

    ; Enable NMI, sprite rendering, including leftmost 8 pixels.
    lda #%10000000
    sta PPUCTRL
    lda #%00010100
    sta PPUMASK

main_loop:
@wait:
    lda frame_serial
    cmp last_frame
    beq @wait
    sta last_frame
    jsr read_pad

    ; Start presses toggle PLAY <-> PAUSED; when game over they restart.
    lda buttons
    and #$10
    beq @no_start
    lda old_buttons
    and #$10
    bne @no_start
    lda run_state
    cmp #2
    beq @restart
    eor #1
    sta run_state
    jmp @no_start
@restart:
    jsr reset_round
@no_start:
    lda buttons
    sta old_buttons
    lda run_state
    bne main_loop
    jsr update_player
    jmp main_loop

; Restart gameplay state without resetting the CPU or PPU.
reset_round:
    lda #0
    sta run_state
    sta score
    sta tick_divider
    sta hazard_tick
    sta game_over
    sta hit_cooldown
    lda #3
    sta lives
    lda #1
    sta target_dir
    lda #$80
    sta player_x
    lda #$70
    sta player_y
    ldx #0
    jsr place_target
    rts

; Strobe 1 then 0; eight reads place A/B/Select/Start/U/D/L/R
; in bit positions 7/6/5/4/3/2/1/0.
read_pad:
    lda #1
    sta PAD1
    lda #0
    sta PAD1
    lda #0
    sta buttons
    ldx #8
@read:
    lda PAD1
    and #1
    lsr a
    rol buttons
    dex
    bne @read
    rts

; Moves one pixel/frame. Boundaries keep an 8x8 tile on-screen.
update_player:
.if GAME_MODE = 2
    lda game_over
    bne @frozen
.endif
    lda buttons
    and #%00000001         ; right
    beq @left
    lda player_x
    cmp #248
    bcs @left
    inc player_x
@left:
    lda buttons
    and #%00000010
    beq @down
    lda player_x
    cmp #8
    bcc @down
    beq @down
    dec player_x
@down:
    lda buttons
    and #%00000100
    beq @up
    lda player_y
    cmp #231
    bcs @up
    inc player_y
@up:
    lda buttons
    and #%00001000
    beq @store
    lda player_y
    cmp #9
    bcc @store
    beq @store
    dec player_y
@store:
    jsr game_tick
.if GAME_MODE = 2
    lda game_over
    beq @active
    lda #2
    sta run_state
@active:
.endif
    ; NMI is allowed to transfer only a fully populated OAM shadow.
    lda #0
    sta oam_ready
    lda player_y
    sec
    sbc #1
    sta $0200
    lda player_x
    sta $0203
    lda target_y
    sec
    sbc #1
    sta $0204
    lda target_x
    sta $0207
    lda score
    clc
    adc #3
    sta $0209
    lda #1
    sta oam_ready
    rts
.if GAME_MODE = 2
@frozen:
    rts
.endif

.include "engine/rules.inc"

; Score selects the next predetermined collectible position.
; This deterministic sequence is a gameplay fixture, not random generation.
place_target:
    lda target_x_positions,x
    sta target_x
    lda target_y_positions,x
    sta target_y
    rts

nmi:
    pha
    txa
    pha
    tya
    pha
    lda oam_ready
    beq @skip_dma
    lda #0
    sta OAMADDR
    lda #$02               ; aligned $0200-$02FF OAM shadow
    sta OAMDMA
@skip_dma:
    inc frame_serial
    pla
    tay
    pla
    tax
    pla
    rti

irq:
    rti

.segment "VECTORS"
.word nmi, reset, irq

.segment "CHR"
.incbin "build/starter.chr"
