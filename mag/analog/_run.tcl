load tsense_analog
select top cell
flatten tsense_analog_flat
load tsense_analog_flat
select top cell
extract all
ext2spice lvs
ext2spice cthresh 0.01
ext2spice -o tsense_analog.fcx.spice
quit -noprompt
