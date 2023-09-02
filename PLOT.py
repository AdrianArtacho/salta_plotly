#---- default variables
gen_filename = 'test'
#---------------------

import json_write
json_write.main(gen_filename)

import generate_csv
generate_csv.main(gen_filename)

import ridgeplot
ridgeplot.main(gen_filename)