import pandas as pd
import re
from janome.tokenizer import Tokenizer
from config import MIN_RATING

class DataPreprocessor:
    """データの前処理を行うクラス"""
    
    def __init__(self):
        """初期化"""
        self.tokenizer = Tokenizer()
    
    def preprocess_data(self, df):
        """データの前処理を実行"""
        if df.empty:
            return df
        
        # データのクリーニング
        df = self._clean_data(df)
        
        # 評価フィルタリング
        df = self._filter_by_rating(df)
        
        # テキストの正規化
        df = self._normalize_text(df)
        
        # 特徴量の作成
        df = self._create_features(df)
        
        return df
    
    def _clean_data(self, df):
        """データのクリーニング"""
        # 欠損値の処理
        df = df.dropna(subset=['title', 'author'])
        
        # 重複の削除
        df = df.drop_duplicates(subset=['title', 'author'])
        
        # 評価の正規化（1-5の範囲に制限）
        df['rating'] = df['rating'].clip(1, 5)
        
        return df
    
    def _filter_by_rating(self, df):
        """評価によるフィルタリング"""
        if MIN_RATING > 0:
            df = df[df['rating'] >= MIN_RATING]
        
        return df
    
    def _normalize_text(self, df):
        """テキストの正規化"""
        # タイトルの正規化
        df['title_normalized'] = df['title'].apply(self._normalize_text_field)
        
        # 著者の正規化
        df['author_normalized'] = df['author'].apply(self._normalize_text_field)
        
        # カテゴリーの正規化
        df['category_text'] = df['category'].apply(self._normalize_categories)
        
        return df
    
    def _normalize_text_field(self, text):
        """テキストフィールドの正規化"""
        if pd.isna(text) or text == "":
            return ""
        
        # 小文字化
        text = str(text).lower()
        
        # 記号の削除（一部の記号は保持）
        text = re.sub(r'[^\w\s]', '', text)
        
        # 複数の空白を単一の空白に
        text = re.sub(r'\s+', ' ', text)
        
        # 前後の空白を削除
        text = text.strip()
        
        return text
    
    def _normalize_categories(self, categories):
        """カテゴリーの正規化"""
        if not categories or len(categories) == 0:
            return ""
        
        # カテゴリーを文字列に結合
        category_text = " ".join(categories)
        
        # 正規化
        return self._normalize_text_field(category_text)
    
    def _create_features(self, df):
        """特徴量の作成"""
        # 結合テキスト（タイトル + 著者 + カテゴリー）
        df['combined_text'] = (
            df['title_normalized'] + " " + 
            df['author_normalized'] + " " + 
            df['category_text']
        )
        
        # テキスト長
        df['text_length'] = df['combined_text'].str.len()
        
        return df
    
    def tokenize_text(self, text):
        """テキストの形態素解析"""
        if not text:
            return []
        
        tokens = self.tokenizer.tokenize(text)
        return [token.surface for token in tokens if token.surface.strip()]
    
    def get_tokenized_text(self, df):
        """トークン化されたテキストを取得"""
        df['tokens'] = df['combined_text'].apply(self.tokenize_text)
        return df 