; Shared NES 6502 gameplay mechanics. GAME_MODE: 0 collect, 1 chase, 2 survival.
; All entry points run on main thread after controller sampling.
game_tick:
.if GAME_MODE = 0
    jsr detect_overlap
    bcc @done
    jsr award_point
.elseif GAME_MODE = 1
    jsr chase_target
    jsr detect_overlap
    bcc @done
    jsr award_point
.elseif GAME_MODE = 2
    lda game_over
    bne @done
    jsr survival_target
    lda hit_cooldown
    beq @check_hit
    dec hit_cooldown
    jmp @score_time
@check_hit:
    jsr detect_overlap
    bcc @score_time
    dec lives
    lda lives
    beq @end_game
    lda #45
    sta hit_cooldown
    ldx lives
    jsr place_target
@score_time:
    inc tick_divider
    lda tick_divider
    cmp #60
    bcc @done
    lda #0
    sta tick_divider
    jsr award_survival_point
    jmp @done
@end_game:
    lda #1
    sta game_over
.endif
@done:
    rts

; Carry set if player and target 8x8 bounding rectangles overlap.
detect_overlap:
    lda player_x
    sec
    sbc target_x
    clc
    adc #7
    cmp #15
    bcs @miss
    lda player_y
    sec
    sbc target_y
    clc
    adc #7
    cmp #15
    bcs @miss
    sec
    rts
@miss:
    clc
    rts

award_point:
    inc score
    lda score
    cmp #10
    bcc @place
    lda #0
    sta score
@place:
    ldx score
    jsr place_target
    rts

award_survival_point:
    inc score
    lda score
    cmp #10
    bcc @done
    lda #0
    sta score
@done:
    rts

chase_target:
    inc tick_divider
    lda tick_divider
    cmp #4
    bcc @done
    lda #0
    sta tick_divider
    lda target_dir
    beq @left
@right:
    lda target_x
    cmp #232
    bcc @step_right
    lda #0
    sta target_dir
    dec target_x
    rts
@step_right:
    inc target_x
    rts
@left:
    lda target_x
    cmp #16
    bcc @reverse
    beq @reverse
    dec target_x
    rts
@reverse:
    lda #1
    sta target_dir
    inc target_x
@done:
    rts

survival_target:
    inc hazard_tick
    lda hazard_tick
    cmp #4
    bcc @done
    lda #0
    sta hazard_tick
    lda target_x
    cmp player_x
    beq @done
    bcc @right
    dec target_x
    rts
@right:
    inc target_x
@done:
    rts
