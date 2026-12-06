(synthetic example NC — not a real production program)
O0001
G90 G54 G17
T01 M06
S2000 M03
G0 X0. Y0. Z50.
G1 Z0. F200.
G1 X50. Y0. F400.
G1 X50. Y50.
G0 Z50.
T02 M06
G00 X0 Y50
G01 Z-2. F150
G01 X50.
; synthetic end
M30
