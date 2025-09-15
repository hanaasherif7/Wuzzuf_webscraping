import os
import requests
from bs4 import BeautifulSoup
import pandas as pd
import urllib.parse 

job_name = ("Data Analyst","Data Scientist","Data Engineer")  
job_title, company, Country,City, Area, publish_time, Link,Job_type, work_place=[],[],[],[],[],[],[],[],[]
#for job in Jobs:
for job_name in job_name:
    for page in range(0, 15):
        parsed_job = urllib.parse.quote(job_name)
        url = f'https://wuzzuf.net/search/jobs/?a=navbg%7Cspbg&filters%5Bcountry%5D%5B0%5D=United%20Arab%20Emirates&q={job_name}&start='+str(page)
        response = requests.get(url)
        soup = BeautifulSoup(response.content, 'html.parser')
        job_cards = soup.find_all('div', class_='css-ghe2tq e1v1l3u10')

        for card in job_cards:
            jobTitle = card.find("h2",class_ ="css-193uk2c")
            job_title.append(jobTitle.text.strip())

            company_name = card.find("a",class_="css-ipsyv7")
            company.append(company_name.text.strip())
            
            location = card.find("span",class_="css-16x61xq")
            if location:
                loc_parts = location.text.split(',')
                Country.append(loc_parts[-1].strip() if len(loc_parts) > 0 else "none")
                City.append(loc_parts[0].strip() if len(loc_parts) > 1 else "none")
                Area.append(loc_parts[1].strip() if len(loc_parts) > 2 else "none")
            else:
                Country.append("none")
                City.append("none")
                Area.append("none")
            
            
            publishTime = card.select_one("div[class*='css-eg55jf']")
            if publishTime:
                publish_time.append(publishTime.get_text(strip=False))
            else:
                publish_time.append("none")
            
            job_link =  card.find("a", class_="css-o171kl")
            Link.append(job_link.get('href'))
            
            jobType = card.find("span",class_="css-uc9rga eoyjyou0")
            Job_type.append(jobType.text.strip())
            
            workPlace = card.select_one("span[class*='css-uofntu eoyjyou0']")
            if workPlace:
                work_place.append(workPlace.get_text(strip=True))
            else:
                work_place.append("none")
            
    file_name = f'{job_name}_jobs_wuzzuf.csv'
    df = pd.DataFrame({
        'Job': job_name,
        'Job Title': job_title,
        'Company': company,
        'Country': Country, 
        'City': City,
        'Area': Area,
        'Publish Time': publish_time,
        'Job Link': Link,
        'Job Type': Job_type,
        'Work Place': work_place
    })

    file_path = f"{job_name}_jobs_wuzzuf.csv"
    if not os.path.exists(file_path):
        df.to_csv(file_path, index=False, encoding='utf-8-sig')
    else:
        df_old = pd.read_csv(file_path)
        df_new = df[~ df["Job Link"].isin(df_old["Job Link"])]
        if not df_new.empty:
            df_new.to_csv(file_path, mode='a', header=False, index=False, encoding='utf-8-sig')

        



    


