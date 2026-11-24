"""Round 2 dial sets, stacked by name in fix7_run.py (+F7A +F8 ...)."""
F7A = dict(cliff_push=((1450, 0), (1650, 150), (1800, 250), (2000, 560)))
F8 = dict(dip_shape_pins=((1800, 1.0), (1400, 1.0), (1000, 2.5), (600, 3.0), (200, 3.5), (-200, 3.0), (-600, 2.8), (-1000, 3.5), (-1800, 3.5)))
F9 = dict(cliff_share_scale=((-1400, 1.0), (-1000, 0.7), (-200, 0.7), (200, 1.0)))
# fix 7a round 2 (after review): debris blend and tors aligned in the generator (same dials)
CREST = ((1900, 700), (1500, 960), (1100, 778), (700, 759), (300, 647), (-100, 602), (-500, 634), (-900, 510), (-1300, 487), (-1700, 612))
F7A2 = F7A   # the re-fitted pins (CREST) were tried and lost: 650 m wander 148 to 225, north strip -90 to -108
# fix 8 round 2 (after review): south of 1600 N the pins follow the old trend (2.4 - 0.8 v/km), which the review showed was already closer there
F8B = dict(dip_shape_pins=((1800, 1.0), (1400, 1.0), (1000, 2.5), (600, 3.0), (200, 3.5), (-400, 2.72), (-1000, 3.2), (-1800, 3.84), (-2400, 4.32)))
F8E = dict(F8B, plain_keep=1e9)   # round 2 (failed review): plain kept everywhere
F9B = dict(cliff_deg_pins=((-1300, 38), (-1050, 32), (100, 32), (400, 38)))   # fix 9 round 2: a gentler cliff in the band instead of a smaller one
F8H = dict(F8B, plain_keep=1400.0, dip_crest_ease=((-700, 0), (-300, 450)))   # fix 8 round 3: plain kept south of 3400 N; crest ease north of 1300-1700 N
F10J = dict(joint_stretch=1.0, joint_cut=0.6)   # fix 10: softer, wavier joints (no straight E-W creases)
F11 = dict(tor_share=0.0)                                   # fix 11: tors off (crest beads)
F12 = dict(east_up_shape=2.5, east_up_pins=((-1000, 150), (-400, 200), (1000, 200), (1400, 150)))  # fix 12 (fault 5): east rise sooner at 1600-3000 N, saddle hill-upland 413 -> 437 m (C3 440)
F13 = dict(lip_round_m=20.0)                               # fix 13: round the cliff top 20 m (crest spikes, sharp lip)
F14 = dict(hill_shape=1.5, hill_h_m=155.0, knolls=((3700, 2400, 40.0, 150.0), (3900, 2800, 30.0, 150.0)))  # fix 14 (fault 5 rest): sharper, 15 m higher hill top; C3 knolls
