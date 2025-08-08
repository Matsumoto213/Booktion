import os
from dotenv import load_dotenv

# 環境変数を読み込み
load_dotenv()

# Notion API設定
NOTION_TOKEN = os.getenv('NOTION_TOKEN')
DATABASE_ID = os.getenv('DATABASE_ID')

# レコメンド設定
RECOMMENDATION_COUNT = 3  # おすすめ作品の表示件数
MIN_RATING = 3  # おすすめ候補の最低評価
SIMILARITY_THRESHOLD = 0.1  # 類似度の閾値

# データベースのカラム名（Notionのプロパティ名）
COLUMN_NAMES = {
    'title': 'タイトル',
    'author': '著者',
    'category': 'カテゴリー',
    'rating': '評価',
    'summary': 'あらすじ'  # 将来的に追加予定
} 