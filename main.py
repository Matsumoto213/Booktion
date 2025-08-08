#!/usr/bin/env python3
"""
Booktion - 個人向け読書レコメンドシステム
Notionで管理している読書記録を活用し、類似度からおすすめ作品を提示
"""

import sys
import argparse
from data_fetcher import NotionDataFetcher
from data_preprocessor import DataPreprocessor
from recommender import BookRecommender
from config import RECOMMENDATION_COUNT

def display_book_info(book_data):
    """書籍情報を表示"""
    print(f"タイトル: {book_data['title']}")
    print(f"著者: {book_data['author']}")
    print(f"ジャンル: {', '.join(book_data['category']) if book_data['category'] else '未設定'}")
    print(f"評価: {book_data['rating']}")

def display_recommendations(recommendations):
    """推薦結果を表示"""
    if not recommendations:
        print("おすすめ作品が見つかりませんでした。")
        return
    
    print(f"\n【おすすめ作品 Top{len(recommendations)}】")
    for i, rec in enumerate(recommendations, 1):
        categories = ', '.join(rec['category']) if rec['category'] else '未設定'
        similarity = rec['similarity']
        print(f"{i}. {rec['title']}（著者: {rec['author']}, ジャンル: {categories}, 評価: {rec['rating']}, 類似度: {similarity:.3f}）")

def interactive_mode():
    """インタラクティブモード"""
    print("=== Booktion - 読書レコメンドシステム ===")
    print("インタラクティブモードを開始します...")
    
    try:
        # データ取得
        print("\n1. Notionからデータを取得中...")
        fetcher = NotionDataFetcher()
        df = fetcher.fetch_books()
        
        if df.empty:
            print("エラー: データを取得できませんでした。")
            return
        
        # データ前処理
        print("2. データを前処理中...")
        preprocessor = DataPreprocessor()
        df = preprocessor.preprocess_data(df)
        
        if df.empty:
            print("エラー: 前処理後のデータが空です。")
            return
        
        # レコメンドモデルの学習
        print("3. レコメンドモデルを学習中...")
        recommender = BookRecommender()
        recommender.fit(df)
        
        print(f"\n学習完了！ {len(df)}件の読書記録からレコメンドを生成できます。")
        
        # インタラクティブループ
        while True:
            print("\n" + "="*50)
            print("利用可能な書籍:")
            for i, book in df.iterrows():
                print(f"- {book['title']} (著者: {book['author']})")
            
            print("\n操作を選択してください:")
            print("1. 書籍を選択してレコメンド")
            print("2. 終了")
            
            choice = input("\n選択 (1-2): ").strip()
            
            if choice == "1":
                book_title = input("書籍タイトルを入力してください: ").strip()
                if not book_title:
                    print("タイトルを入力してください。")
                    continue
                
                # レコメンド実行
                recommendations = recommender.recommend(book_title)
                
                if recommendations:
                    # 選択された書籍の情報を表示
                    target_book = df[df['title'].str.contains(book_title, case=False, na=False)]
                    if not target_book.empty:
                        print("\n【あなたが選んだ作品】")
                        display_book_info(target_book.iloc[0])
                    
                    # 推薦結果を表示
                    display_recommendations(recommendations)
                else:
                    print(f"'{book_title}' に類似した作品が見つかりませんでした。")
            
            elif choice == "2":
                print("Booktionを終了します。")
                break
            
            else:
                print("無効な選択です。1または2を入力してください。")
    
    except KeyboardInterrupt:
        print("\n\nBooktionを終了します。")
    except Exception as e:
        print(f"エラーが発生しました: {e}")

def batch_mode(book_title, author=None, count=None):
    """バッチモード（コマンドライン引数で実行）"""
    try:
        # データ取得
        fetcher = NotionDataFetcher()
        df = fetcher.fetch_books()
        
        if df.empty:
            print("エラー: データを取得できませんでした。")
            return
        
        # データ前処理
        preprocessor = DataPreprocessor()
        df = preprocessor.preprocess_data(df)
        
        if df.empty:
            print("エラー: 前処理後のデータが空です。")
            return
        
        # レコメンドモデルの学習
        recommender = BookRecommender()
        recommender.fit(df)
        
        # レコメンド実行
        recommendations = recommender.recommend(book_title, author, count)
        
        if recommendations:
            # 選択された書籍の情報を表示
            target_book = df[df['title'].str.contains(book_title, case=False, na=False)]
            if not target_book.empty:
                print("【あなたが選んだ作品】")
                display_book_info(target_book.iloc[0])
            
            # 推薦結果を表示
            display_recommendations(recommendations)
        else:
            print(f"'{book_title}' に類似した作品が見つかりませんでした。")
    
    except Exception as e:
        print(f"エラーが発生しました: {e}")

def main():
    """メイン関数"""
    parser = argparse.ArgumentParser(description='Booktion - 読書レコメンドシステム')
    parser.add_argument('--title', '-t', help='書籍タイトル')
    parser.add_argument('--author', '-a', help='著者名')
    parser.add_argument('--count', '-c', type=int, default=RECOMMENDATION_COUNT, 
                       help=f'推薦件数 (デフォルト: {RECOMMENDATION_COUNT})')
    parser.add_argument('--interactive', '-i', action='store_true', 
                       help='インタラクティブモード')
    
    args = parser.parse_args()
    
    if args.interactive:
        interactive_mode()
    elif args.title:
        batch_mode(args.title, args.author, args.count)
    else:
        print("使用方法:")
        print("  python main.py --interactive  # インタラクティブモード")
        print("  python main.py --title '書籍タイトル'  # バッチモード")
        print("  python main.py --title '書籍タイトル' --author '著者名'  # 著者も指定")

if __name__ == "__main__":
    main() 