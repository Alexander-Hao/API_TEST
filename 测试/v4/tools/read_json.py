import json

#打开文件并调用load方法
def read_json(path):
    with open("v4/data/"+path,"r",encoding="utf-8") as f:
        return json.load(f)