# -*- coding: utf-8 -*-
"""
Created on Sun Jun 29 13:30:32 2025

@author: The Eurypterid
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd

url_str = r'https://x12.org/codes/claim-adjustment-reason-codes'

site_text = requests.get(url_str).text

soup_on_table = BeautifulSoup(site_text,'html.parser')

get_table = soup_on_table.find('table', id = 'codelist')

get_rows = get_table.find_all('tr')

CARC_lst = []
row_lst = []

for i , row_entry in enumerate(get_rows):
    row_lst = [i]
    col_entries = row_entry.find_all(['td'])
    for j , col_entry in enumerate(col_entries):
        entry_str = col_entry.get_text().strip()
        if entry_str.find('Start:') < 0:
            row_lst.append(entry_str)
        else: 
            row_lst.append(entry_str[: entry_str.find('Start:') - 1])
            
            aft_str = entry_str[entry_str.find('Start:'):]
            row_lst.append(aft_str[7:17])

            mdfd_str = ''
            stop_str= '' 
            nt_str= ''
            if aft_str.find('Modified:') > 0: 
                mdfd_str = aft_str[aft_str.find('Modified:')+10 : aft_str.find('Modified:') + 20]
            row_lst.append(mdfd_str)
            if aft_str.find('Stop:') > 0: 
                stop_str = aft_str[aft_str.find('Stop:')+6 : aft_str.find('Stop:') + 16]
            row_lst.append(stop_str)
            if aft_str.find('Notes:') > 0:
                nt_str = aft_str[aft_str.find('Notes:')+7 : ]
            row_lst.append(nt_str)
    CARC_lst.append(row_lst)

    
colnames = ['seq', 'code', 'description', 'start', 'modified', 'stop', 'notes']
#parse description for start, mdfd, stop, notes?
    
CARC_df = pd.DataFrame(CARC_lst[:] , columns = colnames , parse_dates=['start', 'stop', 'modified'])



