import os

import requests

API_URL = "https://api.deepseek.com/chat/completions"
MODEL = "deepseek-chat"

def ask(prompt):
    """把一段话发给模型，返回它的一段话。出错时返回人话，不抛异常。"""
    key = os.environ["DEEPSEEK_API_KEY"]
    headers = {
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": MODEL,
        "messages": [{"role": "user", "content": prompt}],
    }
    try:
        resp = requests.post(API_URL, headers=headers, json=payload, timeout=60)
        resp.raise_for_status()
        return resp.json()["choices"][0]["message"]["content"]
    except requests.RequestException as e:
        return f"AI 服务暂时不可用：{e}"

def review_student(name, score, average):
    """三个基本类型进，一段中文点评出。不认识 Student。"""
    gap = score - average

    if gap >= 0:
        position = f"高于平均分 {gap:.1f} 分"
    else:
        position = f"低于平均分 {-gap:.1f} 分"

    prompt = (
        f"你是一位耐心但直接的老师。学生 {name} 这次考了 {score} 分，"
        f"全班平均分是 {average:.1f} 分，他{position}。"
        f"请用两三句话点评：先说他处在什么位置，再给一条具体可执行的学习建议。"
        f"不要客套话，不超过 80 字。"
        f"只能基于以上给出的信息点评，不要假设其他细节（比如错题、课程、学习习惯）。"
        f"如果你觉得这些信息不足以判断原因，就直说'看不出具体原因'，"
        f"不要编造课程、试卷、错题之类的细节。"
    )
    return ask(prompt)
