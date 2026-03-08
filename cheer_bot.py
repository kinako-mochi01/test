"""ネガティブな言葉を、くだらない明るさで返すシンプルなボット。"""

from __future__ import annotations

import random

NEGATIVE_KEYWORDS = [
    "つらい",
    "辛い",
    "しんどい",
    "無理",
    "最悪",
    "疲れた",
    "だるい",
    "落ち込む",
    "悲しい",
    "嫌だ",
    "死にたい",
    "もうだめ",
    "眠い",
    "ねむい",
]

WORK_KEYWORDS = ["仕事", "会社", "残業", "出勤", "職場"]
SLEEPY_KEYWORDS = ["眠い", "ねむい"]

SILLY_CHEERS = [
    "まあまあ、落ち込む前に想像して！冷蔵庫のプリンが君に敬礼してるぞ🍮",
    "地球規模で見ると、今日の君は“いい感じのコアラ”レベルでえらい🐨",
    "その気持ち、いったん空に投げよう。たぶん鳩がノリで応援してくれる🕊️",
    "元気がない日は“おにぎりに名前をつける日”にしよう。具は友情だ🍙",
    "大丈夫。人生はときどきバグるけど、君は再起動がうまいタイプです🔁",
    "しんどい時は“深呼吸3回＋変な歩き方10秒”で優勝しよう🏆",
]

WORK_CHEERS = [
    "仕事がしんどい日は、脳内でデスクを“秘密基地”って呼ぼう。急に冒険感が出る🛖",
    "会社モードお疲れさま！今日は“タスクを1個倒した勇者”として自分を表彰しよう🏅",
    "残業級のしんどさだね。いったん肩を回して“よし、次は小ボスだけ”作戦でいこう⚔️",
]

SLEEPY_CHEERS = [
    "めっちゃ眠い時は、目を閉じて3秒だけ“自分は充電中のロボ”って言おう。残り1%から復活だ🤖",
    "眠いのえらい！今の君は“春の陽だまりにいる猫”だから、のび〜ってしてから再開しよう🐈",
    "その眠気、ラスボス級！まず水をひと口、肩をぐるっと回して“よし！”で勝てる⚡",
]


def cheer_up(message: str) -> str:
    """入力メッセージにネガティブ語があれば、くだらなく明るい言葉を返す。"""
    if any(word in message for word in SLEEPY_KEYWORDS):
        return random.choice(SLEEPY_CHEERS)
    if any(word in message for word in WORK_KEYWORDS) and any(
        word in message for word in NEGATIVE_KEYWORDS
    ):
        return random.choice(WORK_CHEERS)
    if any(word in message for word in NEGATIVE_KEYWORDS):
        return random.choice(SILLY_CHEERS)
    return "いいね！その調子！ついでにエア拍手もしとこう👏"


def main() -> None:
    print("ネガティブ言葉を入れると、くだらなく励ますボットです。終了は Ctrl+C")
    while True:
        user_input = input("あなた: ")
        print(f"ボット: {cheer_up(user_input)}")


if __name__ == "__main__":
    main()
