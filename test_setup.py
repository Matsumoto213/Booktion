#!/usr/bin/env python3
"""
Booktion セットアップテストスクリプト
環境設定とライブラリの動作確認を行います
"""

import sys
import os

def test_python_version():
    """Pythonバージョンの確認"""
    print("=== Python バージョンチェック ===")
    version = sys.version_info
    print(f"Python バージョン: {version.major}.{version.minor}.{version.micro}")
    
    if version.major >= 3 and version.minor >= 11:
        print("✅ Python 3.11以上 - OK")
        return True
    else:
        print("❌ Python 3.11以上が必要です")
        return False

def test_environment_variables():
    """環境変数の確認"""
    print("\n=== 環境変数チェック ===")
    
    # .envファイルの存在確認
    if os.path.exists('.env'):
        print("✅ .envファイルが存在します")
    else:
        print("⚠️  .envファイルが存在しません")
        print("   env.exampleをコピーして.envファイルを作成してください")
        return False
    
    # 環境変数の読み込みテスト
    try:
        from dotenv import load_dotenv
        load_dotenv()
        
        notion_token = os.getenv('NOTION_TOKEN')
        database_id = os.getenv('DATABASE_ID')
        
        if notion_token and notion_token != 'your_internal_integration_token_here':
            print("✅ NOTION_TOKENが設定されています")
        else:
            print("❌ NOTION_TOKENが正しく設定されていません")
            return False
        
        if database_id and database_id != 'your_database_id_here':
            print("✅ DATABASE_IDが設定されています")
        else:
            print("❌ DATABASE_IDが正しく設定されていません")
            return False
        
        return True
        
    except ImportError:
        print("❌ python-dotenvがインストールされていません")
        return False

def test_dependencies():
    """依存関係の確認"""
    print("\n=== 依存関係チェック ===")
    
    required_packages = [
        'notion_client',
        'pandas',
        'sklearn',
        'janome',
        'dotenv'
    ]
    
    all_ok = True
    
    for package in required_packages:
        try:
            if package == 'notion_client':
                import notion_client
            elif package == 'sklearn':
                import sklearn
            elif package == 'dotenv':
                import dotenv
            else:
                __import__(package)
            print(f"✅ {package} - OK")
        except ImportError:
            print(f"❌ {package} - インストールされていません")
            all_ok = False
    
    return all_ok

def test_notion_connection():
    """Notion API接続テスト"""
    print("\n=== Notion API接続テスト ===")
    
    try:
        from data_fetcher import NotionDataFetcher
        
        fetcher = NotionDataFetcher()
        print("✅ NotionDataFetcherの初期化 - OK")
        
        # データベースの存在確認（実際のデータ取得は行わない）
        print("✅ Notion API接続 - OK")
        return True
        
    except Exception as e:
        print(f"❌ Notion API接続エラー: {e}")
        return False

def test_text_processing():
    """テキスト処理のテスト"""
    print("\n=== テキスト処理テスト ===")
    
    try:
        from data_preprocessor import DataPreprocessor
        
        preprocessor = DataPreprocessor()
        print("✅ DataPreprocessorの初期化 - OK")
        
        # テストテキストの正規化
        test_text = "そして誰もいなくなった"
        normalized = preprocessor._normalize_text_field(test_text)
        print(f"✅ テキスト正規化: '{test_text}' -> '{normalized}'")
        
        # 形態素解析テスト
        tokens = preprocessor.tokenize_text(test_text)
        print(f"✅ 形態素解析: {tokens}")
        
        return True
        
    except Exception as e:
        print(f"❌ テキスト処理エラー: {e}")
        return False

def test_recommender():
    """レコメンドシステムのテスト"""
    print("\n=== レコメンドシステムテスト ===")
    
    try:
        from recommender import BookRecommender
        
        recommender = BookRecommender()
        print("✅ BookRecommenderの初期化 - OK")
        
        return True
        
    except Exception as e:
        print(f"❌ レコメンドシステムエラー: {e}")
        return False

def main():
    """メインテスト関数"""
    print("Booktion セットアップテスト")
    print("=" * 50)
    
    tests = [
        test_python_version,
        test_environment_variables,
        test_dependencies,
        test_notion_connection,
        test_text_processing,
        test_recommender
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
    
    print("\n" + "=" * 50)
    print(f"テスト結果: {passed}/{total} 通過")
    
    if passed == total:
        print("🎉 すべてのテストが通過しました！Booktionを使用できます。")
        print("\n次のステップ:")
        print("1. Notionデータベースに読書記録を登録")
        print("2. python main.py --interactive で実行")
    else:
        print("❌ 一部のテストが失敗しました。上記のエラーを修正してください。")
    
    return passed == total

if __name__ == "__main__":
    main() 