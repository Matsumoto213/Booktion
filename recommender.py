import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from config import RECOMMENDATION_COUNT, SIMILARITY_THRESHOLD

class BookRecommender:
    """書籍レコメンドシステム"""
    
    def __init__(self):
        """初期化"""
        self.vectorizer = TfidfVectorizer(
            max_features=1000,
            stop_words=None,  # 日本語のため、手動でストップワードを設定
            ngram_range=(1, 2),
            min_df=1,
            max_df=0.95
        )
        self.similarity_matrix = None
        self.books_df = None
    
    def fit(self, df):
        """モデルの学習"""
        if df.empty:
            raise ValueError("データが空です")
        
        self.books_df = df.copy()
        
        # TF-IDFベクトル化
        combined_texts = df['combined_text'].fillna('')
        tfidf_matrix = self.vectorizer.fit_transform(combined_texts)
        
        # コサイン類似度行列の計算
        self.similarity_matrix = cosine_similarity(tfidf_matrix)
        
        print(f"モデル学習完了: {len(df)}件のデータで学習")
    
    def recommend(self, book_title, author=None, top_n=None):
        """指定された書籍に類似した作品を推薦"""
        if self.books_df is None or self.similarity_matrix is None:
            raise ValueError("モデルが学習されていません。fit()を先に実行してください。")
        
        if top_n is None:
            top_n = RECOMMENDATION_COUNT
        
        # 対象書籍のインデックスを取得
        target_idx = self._find_book_index(book_title, author)
        
        if target_idx is None:
            print(f"エラー: '{book_title}' が見つかりませんでした。")
            return []
        
        # 類似度を取得
        similarities = self.similarity_matrix[target_idx]
        
        # 推薦結果を取得
        recommendations = self._get_recommendations(target_idx, similarities, top_n)
        
        return recommendations
    
    def _find_book_index(self, title, author=None):
        """書籍のインデックスを検索"""
        # タイトルで検索
        mask = self.books_df['title'].str.contains(title, case=False, na=False)
        
        if author:
            # 著者も指定されている場合
            author_mask = self.books_df['author'].str.contains(author, case=False, na=False)
            mask = mask & author_mask
        
        matching_indices = self.books_df[mask].index
        
        if len(matching_indices) == 0:
            return None
        
        # 最初のマッチを返す
        return matching_indices[0]
    
    def _get_recommendations(self, target_idx, similarities, top_n):
        """推薦結果を取得"""
        # 類似度とインデックスのペアを作成
        similarity_pairs = list(enumerate(similarities))
        
        # 類似度で降順ソート
        similarity_pairs.sort(key=lambda x: x[1], reverse=True)
        
        recommendations = []
        
        for idx, similarity in similarity_pairs:
            # 自分自身は除外
            if idx == target_idx:
                continue
            
            # 類似度が閾値未満の場合は除外
            if similarity < SIMILARITY_THRESHOLD:
                continue
            
            # 推薦作品の情報を取得
            book_info = self.books_df.iloc[idx]
            
            recommendation = {
                'title': book_info['title'],
                'author': book_info['author'],
                'category': book_info['category'],
                'rating': book_info['rating'],
                'similarity': similarity
            }
            
            recommendations.append(recommendation)
            
            # 指定された件数に達したら終了
            if len(recommendations) >= top_n:
                break
        
        return recommendations
    
    def get_all_recommendations(self, top_n=None):
        """全書籍の推薦結果を取得（デバッグ用）"""
        if top_n is None:
            top_n = RECOMMENDATION_COUNT
        
        all_recommendations = {}
        
        for idx, book in self.books_df.iterrows():
            similarities = self.similarity_matrix[idx]
            recommendations = self._get_recommendations(idx, similarities, top_n)
            
            all_recommendations[book['title']] = recommendations
        
        return all_recommendations
    
    def get_similarity_matrix(self):
        """類似度行列を取得（デバッグ用）"""
        return self.similarity_matrix 