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

def _judge(gap):
    """把差距翻成档位和建议。纯代码，模型不参与。"""
    if gap >= 10:
        return "明显高于平均水平", "保持现在的节奏，可以试着挑战一点更难的题。"
    elif gap >= 0:
        return "略高于平均水平", "基础已经稳了，把偶尔失分的地方补一补就行。"
    elif gap > -10:
        return "略低于平均水平", "差距不大，把错得最多的那一类题集中练一遍就够。"
    else:
        return "明显低于平均水平", "先把最基础的部分重新过一遍，别急着做难题。"

def _looks_wrong(text, level, score):
    """模型返回里丢了档位词或分数，就算不合格。"""
    return level not in text or str(score) not in text

def review_student(name, score, average):
    """三个基本类型进，一段中文点评出。不认识 Student。"""
    gap = score - average

    if gap >= 0:
        position = f"高于平均分 {gap:.1f} 分"
    else:
        position = f"低于平均分 {-gap:.1f} 分"

    level, advice = _judge(gap)

    fact = f"{name} 这次考了 {score} 分，{position}，{level}。{advice}"
    
    prompt = (
        f"把下面这段评价改写得自然、口语化，像老师随口说的话。\n"
        f"规矩：数字一个都不能改，不能增加原文没有的信息。\n"
        f"原文：{fact}\n"
        f"只输出改写后的那一句话，不超过 60 字。"
    )
    text =  ask(prompt)
    
    if _looks_wrong(text, level, score):
        return fact
    
    return text
