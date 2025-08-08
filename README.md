# Booktion - 個人向け読書レコメンドシステム

Notionで管理している読書記録を活用し、小説の内容やジャンルの類似度からおすすめ作品を提示する個人向けレコメンドシステムです。

## 概要

既存のレコメンドサービスは汎用的すぎて個人の嗜好を十分に反映できないため、自分専用の高精度なレコメンドを作成することを目的としています。

## 機能

- **Notion連携**: Notion APIを使用して読書記録を自動取得
- **TF-IDFベクトル化**: タイトル、著者、ジャンルから特徴量を抽出
- **コサイン類似度**: 類似度に基づくレコメンド
- **日本語対応**: Janomeを使用した日本語形態素解析
- **CLIインターフェース**: コマンドラインとインタラクティブモード

## セットアップ

### 1. 環境準備

```bash
# Python 3.11以上が必要
python --version

# 仮想環境を作成（推奨）
python -m venv venv
source venv/bin/activate  # macOS/Linux
# venv\Scripts\activate  # Windows
```

### 2. 依存関係のインストール

```bash
pip install -r requirements.txt
```

### 3. Notion API設定

#### 3.1 Notion APIキーの取得

1. [Notion Developers](https://developers.notion.com/) にアクセス
2. "New integration" をクリック
3. インテグレーション名を入力（例: "Booktion"）
4. "Submit" をクリック
5. "Internal Integration" を選択
6. "Submit" をクリック
7. "Internal Integration Token" をコピー

#### 3.2 データベースの作成

1. Notionで新しいページを作成
2. データベースを追加（`/database`）
3. 以下のプロパティを設定：
   - **タイトル**: タイトル型（必須）
   - **著者**: テキスト型（必須）
   - **カテゴリー**: マルチセレクト型（必須）
   - **評価**: 数値型（必須、1-5）

#### 3.3 データベースIDの取得

1. データベースページを開く
2. URLからデータベースIDを取得
   - URL例: `https://www.notion.so/workspace/1234567890abcdef1234567890abcdef?v=...`
   - データベースID: `1234567890abcdef1234567890abcdef`

#### 3.4 インテグレーションの追加

1. データベースページで右上の "..." をクリック
2. "Add connections" を選択
3. 作成したインテグレーションを追加

#### 3.5 環境変数の設定

`.env` ファイルを作成：

```bash
# .env
NOTION_TOKEN=your_internal_integration_token_here
DATABASE_ID=your_database_id_here
```

### 4. 初期データの登録

Notionデータベースに最低10件以上の読書記録を登録してください。

例：
- タイトル: そして誰もいなくなった
- 著者: アガサ・クリスティ
- カテゴリー: ミステリー
- 評価: 5

## 使用方法

### インタラクティブモード

```bash
python main.py --interactive
```

### バッチモード

```bash
# タイトルで検索
python main.py --title "そして誰もいなくなった"

# 著者も指定
python main.py --title "そして誰もいなくなった" --author "アガサ・クリスティ"

# 推薦件数を指定
python main.py --title "そして誰もいなくなった" --count 5
```

## 出力例

```
【あなたが選んだ作品】
タイトル: そして誰もいなくなった
著者: アガサ・クリスティ
ジャンル: ミステリー
評価: 5

【おすすめ作品 Top3】
1. ゴルフ場殺人事件（著者: アガサ・クリスティ, ジャンル: ミステリー, 評価: 4, 類似度: 0.856）
2. オリエント急行の殺人（著者: アガサ・クリスティ, ジャンル: ミステリー, 評価: 5, 類似度: 0.823）
3. 十角館の殺人（著者: 綾辻行人, ジャンル: ミステリー, 評価: 5, 類似度: 0.745）
```

## プロジェクト構造

```
booktion/
├── main.py               # エントリーポイント
├── config.py             # APIキー・DB ID管理
├── data_fetcher.py       # Notion APIからデータ取得
├── data_preprocessor.py  # テキスト整形
├── recommender.py        # レコメンドロジック
├── requirements.txt      # ライブラリ
├── .env                  # 環境変数（Git管理対象外）
└── README.md             # 説明書
```

## 技術スタック

- **言語**: Python 3.11
- **データ取得**: Notion API（notion-client）
- **データ処理**: Pandas
- **日本語形態素解析**: Janome
- **ベクトル化**: scikit-learn TfidfVectorizer
- **類似度計算**: scikit-learn cosine_similarity

## 今後の拡張案

- [ ] Notionページに「おすすめリスト」として自動追加
- [ ] Webアプリ化（Streamlit/Flask）
- [ ] LINE Bot経由で通知
- [ ] 協調フィルタリングの追加
- [ ] 深層学習による推薦

## トラブルシューティング

### よくあるエラー

1. **"NOTION_TOKENが設定されていません"**
   - `.env` ファイルが正しく作成されているか確認
   - 環境変数が正しく読み込まれているか確認

2. **"データベースからデータを取得できませんでした"**
   - データベースIDが正しいか確認
   - インテグレーションがデータベースに追加されているか確認
   - データベースにデータが登録されているか確認

3. **"モデルが学習されていません"**
   - データが正しく取得されているか確認
   - 前処理でデータが空になっていないか確認

## ライセンス

個人利用を目的としたプロジェクトです。

## 貢献

プルリクエストやイシューの報告を歓迎します。 