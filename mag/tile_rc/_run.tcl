lef read ../../digital/final/lef/tsense_digital.lef
addpath ../analog
addpath ../tile
load tt_um_commoncentroid_tempsense
select top cell
flatten tile_rc
load tile_rc
foreach {n y} {chop 132.25 bs 131.55 comp 130.85} {
  box 85.4um [expr {$y - 0.1}]um 85.9um [expr {$y + 0.1}]um
  label $n FreeSans 0.2u -met3
  port make
}
save tile_rc
select top cell
extract all
ext2spice lvs
ext2spice cthresh 0.01
ext2spice -o tile.fcx.spice
ext2sim labels on
ext2sim
extresist tolerance 10
extresist all
ext2spice lvs
ext2spice cthresh 0.01
ext2spice extresist on
ext2spice -o tile.rcx.spice


quit -noprompt
