# 変更履歴

[![en](https://img.shields.io/badge/lang-en-red.svg)](CHANGELOG.md) [![ja](https://img.shields.io/badge/lang-ja-yellow.svg)](CHANGELOG.ja.md)

[![GitHub](https://img.shields.io/badge/GitHub-repository-black)](https://github.com/ohara-lab-su/cap_inspector) [![GitHub Pages](https://img.shields.io/badge/GitHub-Pages-blue)](https://ohara-lab-su.github.io/cap_inspector/ja/) [![Ohara Lab](https://img.shields.io/badge/Ohara-Lab-green)](https://ohara-lab-su.github.io/)

## v0.2.3 (2026-12-24)

- bugfix
  <!-- modified by K.NAKADA (kengo.nakada@gmail.com,kengo.nakada@mat.shimane-u.ac.jp) -->

## v0.2.2 (2026-12-22)

- パッケージの `__version__` と `version.py` の `version()` で、
  インストールした配布物の版を取得できる。版番号は pyproject.toml で管理する。
  <!-- modified by Kengo NAKADA (kengo.nakada@gmail.com) -->

- 既存の機器の DeviceProxy 登録から共通 Factory の型を更新できる。
  `install-pyi.py` はモジュールとしてもファイルとしても起動できる。
  <!-- modified by Kengo NAKADA (kengo.nakada@gmail.com) -->

## 0.2.1

### DeviceProxy Factory の型補完に関する重大な不具合の修正

- 0.2.0 では `install-pyi.py` が欠けていたため、インストール後に
  `python -m cap_inspector.install-pyi` で共通 Factory の型補完を更新できませんでした。
  0.2.1 ではこのモジュールを同梱し、`device-proxy-factory>=0.0.2` を必須にしました。
- 更新後、IDE と同じ Python で上記のコマンドを一度実行してください。
  他機器の型情報を保持し、CapInspector の戻り型を更新します。
  実行時の機器登録、同期・非同期の選択、検査処理は変わりません。

[0.2.0 からの更新手順](docs/ja/guide.md)

## 0.2.0

### DeviceProxy Factory 対応

- 検査スクリプトと GUI で共通の生成方法を使えるように、`cap_inspector.server_grpc` の
  読み込み時に `CapInspector` を gRPC に登録します。共通の `DeviceProxy` がこの登録を使います。
- `DeviceProxy("CapInspector")` は `AsyncCapInspectorClient` を返します。
  検査や設定には `await`、画像配信には `async for` を使います。
  `async_mode=False` で `SyncCapInspectorClient` を選ぶと、従来の同期呼び出しを保てます。
- 遠隔検査、GUI、JSON、基準線と換算係数、個別・一括設定の5つの例を同期の共通入口に移行しました。
  両クライアントとも設定ファイルを利用側で読み書きし、画像と判定結果をストリームで受け取ります。
- 従来の `CapInspectorClient` も直接生成できます。検出条件、合否判定、サーバーの起動方法は同じです。

### 配布と型情報

- `grpc-frame>=0.6.0` と `device-proxy-factory` を依存関係に追加しました。
- 同期・非同期・従来の3クライアントの型スタブと `py.typed` を同梱します。
  従来の型宣言も引数なしの `is_open()`、`is_closed()` に合わせました。

## 0.1.1

- 日英の README と変更履歴を整理し、認識手順、検査状態、設定、利用例を Pages にまとめました。
  docstring から API リファレンスを生成し、PyPI 公開用のワークフローを追加しました。
  このタグの配布設定は 0.1.0 のままです。

## 0.1.0

### 変更

- 色抽出だけに依存した判定を見直し、形状・傾き・底面位置・浮き量を明示的な条件として組み合わせることで、照明条件の変化による誤認識を抑え、
  検査の安定性と再現性を高める構成に変更。

- HSVの低彩度・高輝度による白色キャップ検出を、赤色の2つの色相領域を利用する検出方式に変更。
- 画像中央上部のROI内から最大候補を選択する方式を、画像全体の面積閾値を超える外部輪郭をすべて処理する方式に変更。
- マスク整形を3 × 3カーネルのクロージング→オープニングから、5 × 5カーネルのオープニング→クロージングに変更。
- キャップの傾き、縦横比、底面位置の計測を最小面積回転矩形に基づく方式に変更。
- 校正した閉栓キャップを位置基準とする方式を廃止し、設定した瓶の基準線と固定の画素・距離換算係数を使用する方式に変更。
- 開栓判定を校正位置から5 mm以上という片側閾値から、目標浮き量と許容差による判定（初期値3.5 ± 1.0 mm）に変更。
  閉栓判定は0.5 ± 1.0 mmを目標とし、両判定とも形状条件を併用。
- `inspect(mode)` に画像取得と判定処理を集約し、`is_open()` と `is_closed()` は直近の判定フラグを返す方式に変更。
- 基準キャップによる校正処理を検査APIから削除。

### 追加

- gRPCサーバー・クライアント、画像取得・配信、ローカル・遠隔GUIビューアー。
- 運用中のパラメータ更新とJSON形式の設定保存・読込。
- ローカル・遠隔運用の使用例と日英ドキュメント。

## 0.0.0

### 初期実装

- HSV色空間による白色キャップ抽出、モルフォロジー処理、輪郭選別を用いたROI内のキャップ検出。
- キャップの幅からの距離換算、底面位置・寸法・角度の基準値を得る校正処理。
- 校正値との位置・角度・寸法比較による開栓・閉栓判定。
- カメラ画像取得、状態参照、パラメータ管理、画像配信。
