import pandas as pd
from notion_client import Client
from config import NOTION_TOKEN, DATABASE_ID, COLUMN_NAMES

class NotionDataFetcher:
    """Notion APIから読書記録データを取得するクラス"""
    
    def __init__(self):
        """初期化"""
        if not NOTION_TOKEN:
            raise ValueError("NOTION_TOKENが設定されていません。.envファイルを確認してください。")
        if not DATABASE_ID:
            raise ValueError("DATABASE_IDが設定されていません。.envファイルを確認してください。")
        
        self.client = Client(auth=NOTION_TOKEN)
        self.database_id = DATABASE_ID
    
    def fetch_books(self):
        """Notionデータベースから読書記録を取得"""
        try:
            # データベースの全ページを取得
            response = self.client.databases.query(
                database_id=self.database_id
            )
            
            books = []
            for page in response['results']:
                book_data = self._extract_book_data(page)
                if book_data:
                    books.append(book_data)
            
            # DataFrameに変換
            df = pd.DataFrame(books)
            
            if df.empty:
                print("警告: データベースからデータを取得できませんでした。")
                return df
            
            print(f"取得完了: {len(df)}件の読書記録")
            return df
            
        except Exception as e:
            print(f"データ取得エラー: {e}")
            return pd.DataFrame()
    
    def _extract_book_data(self, page):
        """ページから書籍データを抽出"""
        properties = page['properties']
        
        try:
            # タイトル
            title = self._get_title(properties.get(COLUMN_NAMES['title']))
            if not title:
                return None
            
            # 著者
            author = self._get_text(properties.get(COLUMN_NAMES['author']))
            
            # カテゴリー
            categories = self._get_multi_select(properties.get(COLUMN_NAMES['category']))
            
            # 評価
            rating = self._get_number(properties.get(COLUMN_NAMES['rating']))
            
            return {
                'title': title,
                'author': author,
                'category': categories,
                'rating': rating,
                'page_id': page['id']
            }
            
        except Exception as e:
            print(f"データ抽出エラー: {e}")
            return None
    
    def _get_title(self, property_obj):
        """タイトルプロパティから値を取得"""
        if not property_obj or property_obj['type'] != 'title':
            return None
        
        title_parts = property_obj['title']
        if not title_parts:
            return None
        
        return ''.join([part['plain_text'] for part in title_parts])
    
    def _get_text(self, property_obj):
        """テキストプロパティから値を取得"""
        if not property_obj or property_obj['type'] != 'rich_text':
            return ""
        
        text_parts = property_obj['rich_text']
        if not text_parts:
            return ""
        
        return ''.join([part['plain_text'] for part in text_parts])
    
    def _get_multi_select(self, property_obj):
        """マルチセレクトプロパティから値を取得"""
        if not property_obj or property_obj['type'] != 'multi_select':
            return []
        
        return [option['name'] for option in property_obj['multi_select']]
    
    def _get_number(self, property_obj):
        """数値プロパティから値を取得"""
        if not property_obj or property_obj['type'] != 'number':
            return None
        
        return property_obj['number'] 