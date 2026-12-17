# 利用ガイド

[![en](https://img.shields.io/badge/lang-en-red.svg)](https://ohara-lab-su.github.io/cap_inspector/en/guide.html) [![ja](https://img.shields.io/badge/lang-ja-yellow.svg)](https://ohara-lab-su.github.io/cap_inspector/ja/guide.html)

[![GitHub](https://img.shields.io/badge/GitHub-repository-black)](https://github.com/ohara-lab-su/cap_inspector) [![GitHub Pages](https://img.shields.io/badge/GitHub-Pages-blue)](https://ohara-lab-su.github.io/cap_inspector/ja/) [![Ohara Lab](https://img.shields.io/badge/Ohara-Lab-green)](https://ohara-lab-su.github.io/)

## DeviceProxy Factory の導入と型補完

### 1. 新規導入または更新を選ぶ

Python 3.10 以上を使います。型補完には cap_inspector 0.2.1 以上と
device-proxy-factory 0.0.2 以上が必要です。0.2.0 には型更新モジュールがないため、
Factory だけを更新しても補完を設定できません。次のうち該当する手順を一つ実行します。

#### 配布元に両方の対応版がある場合

新規導入では次を実行します。pip が必要な Factory も導入します。

```bash
pip install cap_inspector
```

0.2.0 以前を pip で導入済みの場合は、次のコマンドで更新します。

```bash
pip install --upgrade "cap_inspector>=0.2.1"
```

(upgrade)=
#### 手元の wheel で導入・更新する場合

配布元に必要な版がない場合は、次の2ファイルを同じディレクトリに置き、
そのディレクトリで実行します。ほかの依存パッケージが不足している場合、
pip は設定済みの配布元から取得します。

```bash
pip install --upgrade ./device_proxy_factory-0.0.2-py3-none-any.whl ./cap_inspector-0.2.1-py3-none-any.whl
```

#### 更新結果を確認する

次のコマンドの出力で、両方の `Version` と `Location` を確認します。
IDE で使う Python に必要な版が入っていれば、次回からは型補完だけを更新できます。

```bash
python -m pip show cap_inspector device-proxy-factory
```

### 2. 型補完を更新する

IDE で共通の `DeviceProxy` の戻り型を補完するには、インストール後に
IDE と同じ Python で次のコマンドを一度実行します。pip は自動実行しません。

```bash
python -m cap_inspector.install-pyi
```

このコマンドは CapInspector の型情報だけを更新し、他機器の型情報を保持します。
登録内容の変更時や別の Python 環境で補完を使うときは、同じコマンドを実行します。
サーバーの起動や検査のたびに実行する必要はありません。

作業ディレクトリは任意です。機器名、出力先、オプションを指定する必要はありません。
実行中の Python に対応する `device_proxy_factory-stubs/core.pyi` に戻り型が記録されます。
型更新にはカメラもサーバーも不要で、パッケージの再インストールも行いません。

### 3. IDE で戻り型を確認する

以下のコードをエディターに入力して、`client` の推論型を確認します。
コードを実行するとサーバーへ接続するため、補完の確認だけなら実行は不要です。

```python
import cap_inspector.server_grpc
from device_proxy_factory import DeviceProxy

client = DeviceProxy("CapInspector")
```

省略時と `async_mode=True` では `AsyncCapInspectorClient`、`async_mode=False`
では `SyncCapInspectorClient` と表示されます。[API と型情報](api.md) に対応表があります。
アプリケーションでも上記の import を使います。機器の登録はそのプロセスで
`cap_inspector.server_grpc` を読み込むときに行われます。

モジュールが見つからない場合は、IDE とコマンドが同じ Python を参照しているか、
その環境の cap_inspector が `install-pyi.py` を含むか確認してください。
`update_device_stub` を読み込めない場合は、Factory の導入版が 0.0.2 以上か確認します。

## サーバーの起動と接続先

サンプルはソースの `examples/` にあります。

カメラ側で `examples/server_example.py` の `HOST`、`PORT`、`camera_id` を確認し、
`python examples/server_example.py` を実行します。初期値の `127.0.0.1:50051` は
同じコンピューターからの利用に限られます。別の端末から利用する場合はサーバーの待受先と
クライアントの接続先を合わせてください。各例の `HOST` は個別に設定されています。
[同期・非同期の使用例](examples.md) は同じコンピューターで実行する想定です。

## 目的と撮影条件

画像から候補を抽出した後、輪郭形状・傾き・底面位置と明確な浮き量の許容範囲を組み合わせることで、認識の安定性と再現性を向上させます。カメラ位置を固定し、
瓶の基準線を設定する必要があります。照明変動に対する完全な不変性を保証するものではなく、設置環境ごとに閾値と照明を検証してください。
黒色キャップも対象とするプロジェクトですが、現行の `_detect_cap()` は**赤色抽出のみ**を実装しています。
赤色用HSV閾値で黒色を認識できるわけではありません。

## 画像認識の処理手順

1. BGR画像をHSVに変換し、赤色の2範囲 H=0–10、H=170–180（S=120–255、V=70–255）を結合します。
2. 5×5カーネルでオープニング・クロージングを行い、外部輪郭を抽出します。面積500 pixel²以下の輪郭を除外します。
3. 各輪郭に `cv2.minAreaRect()` を適用し、傾き3°未満、幅/高さ比2.3–2.8を確認します。
4. 回転矩形の最下部2頂点のY座標平均からキャップ底面を求めます。
5. `lift_mm = (BOTTLE_RIM_Y - cap_bottom_y) / MM_TO_PIXEL` で浮き量を算出します。
6. 形状条件を満たしたうえで、閉栓0.5±1.0 mm、開栓3.5±1.0 mmの条件を独立に評価します。

これらは初期設定値であり、あらゆる機構に共通する許容差ではありません。基準線と換算係数は撮影系に合わせて設定してください。条件を満たす複数輪郭を評価し、
最後に処理した輪郭を代表値として保持します。`get_detections()` から各輪郭の結果を取得できます。

## 検査と状態の更新

`inspect(mode)` は1フレームを取得して開閉両方の状態フラグを更新します。`is_open()`、`is_closed()`、`is_safe()`、
`get_status()` は保存された結果を返し、再撮影しません。キャップを検出できなかった場合は検査不合格です。モードは `closed`、
`opened` を指定し、旧表記 `open` は `opened` に正規化されます。

## 設定の保存と読み込み

`get_parameters()` で現在の設定を取得し、`set_parameters({...})` や個別setterで変更します。
`save_parameters(path)` / `load_parameters(path)` はJSONを使用します。
gRPCクライアントの保存・読込先は**クライアント側**です。
