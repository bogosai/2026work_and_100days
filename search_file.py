"""seach file functionality"""

import os
from Search_file_class import SearchRecords



files_prefix = "CAAISD"
# to_find = {1:{"account": "13334-222926",
#            "date": "2025/11/03",
#            "sales_type": "WPP Sales",
#            "products": ["PR-11213", "PR-11234", "PR-11214", "PR-11233"]}
#            }

to_find = {1:{"account": "13334-222926",
           "date": "2025/10/27",
           "sales_type": "WPP Sales",
           "products": ["PR-11213", "PR-11234", "PR-11214", "PR-11233"]}
           }

source_dir = 'z:\\'
target_dir = 'C:\\Python\\ca_files'
os.system("cls")
Srch = SearchRecords(to_find, source_dir, target_dir, files_prefix)

print("starting")
Srch.copy_files()
Srch.unzip_files()
# Srch.search_for_data_in_files()
Srch.search_for_data_pandas()
