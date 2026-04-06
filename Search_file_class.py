"""class implementing the search of the text in the file"""

from zipfile import ZipFile
import gc
import os
import shutil
from datetime import datetime
import pandas as pd


class SearchRecords:
    """used search for data in multiple files"""
    def __init__(self, srch:dict, src:str, dst:str, file_prfx:str):
        self.data_to_search = srch
        self.path_source = src
        self.file_prefix = file_prfx
        self.path_destination = dst
        self.start_date_yyyymmdd = self.clean_date_from_slashes() #20251103"
        self.end_date_yyyymmdd = self.create_cur_datestamp_str()
        self.list_of_zip_files_to_search = []
        self.list_of_txt_files_to_search = []
        self.file_with_results = self.create_cur_timestamp_str() + ".txt"
        self.current_folder = os.getcwd()
        self.create_list_zip_files_based_on_dates() 

    def create_list_zip_files_based_on_dates(self) -> list:
        """create list of file name filters"""
        print("running create_list_zip_files_based_on_dates")
        dates = []
        s_dt = int(self.start_date_yyyymmdd)
        e_dt = int(self.end_date_yyyymmdd)
        for i in range(s_dt, e_dt):
            dates.append(str(i))
        files=os.listdir(self.path_source)
        for i in files:
            for k in dates:
                if k in i and i.startswith(self.file_prefix) and i.lower().endswith(".zip"):
                    self.list_of_zip_files_to_search.append(i)
        print(self.list_of_zip_files_to_search)

    def copy_files(self) -> None:
        """copy files from one directoy to another"""
        print("start copying")
        for fname in self.list_of_zip_files_to_search:
            if not os.path.isfile(os.path.join(self.path_destination, fname)):
                shutil.copy2(os.path.join(self.path_source,fname), self.path_destination)

    def create_cur_timestamp_str(self) -> str:
        """create timestamp text for file name"""
        print("create_cur_timestamp_str")
        return datetime.now().strftime("%Y%m%d-%H%M%S")

    def create_cur_datestamp_str(self) -> str:
        """create timestamp text for file name"""
        print("create_cur_datestamp_str")
        return datetime.now().strftime("%Y%m%d")

    def unzip_files(self) -> None:
        """unzip group of files"""
        print("start unzipping")
        for fname in self.list_of_zip_files_to_search:
            f = fname.replace("zip", "txt")
            dir_cur = self.current_folder
            self.list_of_txt_files_to_search.append(f)
            if not os.path.isfile(os.path.join(dir_cur, f)):                
                with ZipFile(os.path.join(self.path_destination, fname), 'r') as zip:
                    # printing all the contents of the zip file
                    zip.printdir()
                    # extracting all the files
                    print('Extracting all the files now...')
                    zip.extractall()
                    print('Done!')
        print(self.list_of_txt_files_to_search)

    def clean_date_from_slashes(self) -> str:
        """clean the str date from slashes"""
        print("cleaning date from slashes")
        dt = self.data_to_search[1].get("date")
        return dt.replace("/", "")

    def get_result_file_name(self) -> str:
        """get result file name"""
        return self.file_with_results   

    def get_current_folder_name(self) -> str:
        """get result file name"""
        return self.current_folder   

    def get_list_of_txt_files_to_search(self) -> list:
        """get list of files to sear"""
        return self.list_of_txt_files_to_search   

    def search_for_data_pandas(self) -> None:
        """new search for files with Pandas"""
        print("start searching")
        fn = self.get_result_file_name()
        print(fn)
        cur_dir = self.get_current_folder_name()
        print(cur_dir)
        chunk_no = 1
        for filename in self.get_list_of_txt_files_to_search():
            print(f"searching {filename}")
            if os.path.isfile(os.path.join(cur_dir, filename)):
                content = pd.read_csv(os.path.join(cur_dir, filename), sep="|", chunksize=10000)
                for chunk in content:
                    for k, v in self.data_to_search.items():
                        query_text = f"ACCOUNT_CODE =='{v.get('account')}' & START_DATE == '{v.get('date')}' & SALES_TYPE == '{v.get('sales_type')}' & PRODUCT_CODE in {v.get('products')}"
                        temp = chunk.query(query_text)
                        if len(temp) > 0:
                            result = temp.copy()
                            result["filename"] = filename
                            if chunk_no == 1:
                                result1 = result.copy()
                            else:
                                result1 = pd.concat([result1, result], ignore_index = True)
                            chunk_no += 1
                del content
                gc.collect()
        result1.to_csv(fn)

    def search_for_data_in_files(self) -> None:
        """search txt files for data"""
        print("start searching")
        fn = self.get_result_file_name()
        print(fn)
        cur_dir = self.get_current_folder_name()
        print(cur_dir)
        found = {}
        with open(fn, "w") as fw:
            for filename in self.get_list_of_txt_files_to_search():
                if os.path.isfile(os.path.join(cur_dir, filename)):
                    with open(os.path.join(cur_dir, filename), 'r') as f: # open in readonly mode
                        print(filename)
                        line_nb = 0
                        found[f] = {}
                        for ln in f:
                            for k, v in self.data_to_search.items():
                                for pr in v.get('products'):
                                    if v.get("sales_type") in ln and v.get("account") in ln and v.get("date") in ln and pr in ln:
                                        print(f"account {v.get('account')} and date {v.get('date')} and product {pr} in line {ln}")
                                        found[f][line_nb] = {"filename": filename,"account": v.get('account'), "date": v.get("date"), "product": pr}
                                        fw.write(f"filename {filename} account {v.get('account')} and date {v.get('date')} and product {pr} in line {ln}")
                            line_nb += 1
        print(found)