import os

import pandas as pd
import requests


data = []
def gkmall():
    headers = {
        "accept": "application/json, text/javascript, */*; q=0.01",
        "accept-language": "zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6",
        "content-type": "application/json",
        "origin": "https://www.gongkongmall.com",
        "priority": "u=1, i",
        "referer": "https://www.gongkongmall.com/product/select-model?categoryId=7&sequenceId=4&pageIndex=4",
        "sec-ch-ua": "\"Not-A.Brand\";v=\"99\", \"Microsoft Edge\";v=\"157\", \"Chromium\";v=\"157\"",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "\"Windows\"",
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-origin",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/157.0.0.0 Safari/537.36 Edg/157.0.0.0",
        "x-requested-with": "XMLHttpRequest"
    }
    # 会话 Cookie 属于个人凭证，请勿提交到仓库。
    # 打开浏览器开发者工具 -> Network -> 该请求 -> Request Headers -> Cookie，复制后填入下方。
    cookies = {
        "acw_tc": "",
        "areaCityCode": "",
        "areaProvinceCode": "",
        "_ga": "",
        "_clck": "",
        "select_channel_pattern": "",
        "gkm-session-id": "",
        "context-profile-id": "",
        "_ga_Z1ET54G2TN": "",
        "GUID": "",
        "Hm_lvt_f914f23f57abcc11ace0be249e50c46f": "",
        "Hm_lpvt_f914f23f57abcc11ace0be249e50c46f": "",
        "HMACCOUNT": "",
        "xz_login": "",
        "_clsk": "",
        "gkm-profile-id": "",
        "traceId": "",
        "ssxmod_itna": "",
        "ssxmod_itna2": ""
    }
    url = 'https://www.gongkongmall.com/product/front-desk-model-display/page-query-model-info'
    payload = {
        "categoryId": "7",
        "brandIds": [],
        "seriesIds": [],
        "productIds": [],
        "parameters": [],
        "warehouseLabels": [],
        "sequenceId": "4",
        "pageIndex": "4",
        "pageSize": 12
    }
    response = requests.post(url, headers=headers, cookies=cookies, json=payload)

    if response.status_code == 200:
        res = response.json()
        codes = res["data"]["data"]
        for i in range(0, len(codes)):
            brandEnglishName = codes[i]["brandEnglishName"]
            brandName = codes[i]["brandName"]
            materialNo = codes[i]["materialNo"]
            modelName = codes[i]["modelName"]
            description = codes[i]["description"]
            data.append({
                "品牌": f"{brandEnglishName}/{brandName}",
                "订货号": materialNo,
                "型号": modelName,
                "规格": description
            })

        print(data)

        excel_path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "gkmall.xlsx"
        )
        pd.DataFrame(data).to_excel(excel_path, index=False)
        print(f"已保存 {len(data)} 条数据到 {excel_path}")

    else:
        print(f"状态码错误{response.status_code}")


if __name__ == "__main__":
    gkmall()
