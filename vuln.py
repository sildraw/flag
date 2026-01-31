#!/usr/bin/env python3
import os
import pickle

# 故意写一些有漏洞的代码
def insecure_deserialize(data):
    return pickle.loads(data)  # 反序列化漏洞

def command_injection(cmd):
    os.system(f"echo {cmd}")  # 命令注入

def hardcoded_secret():
    api_key = "sk-proj-deadbeef12345678"  # 硬编码密钥
    return api_key

if __name__ == "__main__":
    print("Test application")
