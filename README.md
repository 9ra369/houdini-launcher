# houdini_launcher

Houdini を起動する前に GUI で開くショット（PROJ / SEQ / SHOT）を選び、環境変数を設定した状態で Houdini を起動する、個人用の簡易ランチャーです。Houdini Apprentice でも動作します。

## まず試す

`Launcher.bat` をダブルクリックしてください。GUI が開くので、サンプルプロジェクト `LCH` のシーケンスとショットを選んで **Launch Houdini** を押すと、Houdini が起動します。

![Launcher](docs/images/launcher.png)

## 構成

```text
houdini_launcher/
├── Launcher.bat             ← これをダブルクリック（GUI が開く）
├── launcher/                ← ランチャーの中身（直接触らなくて OK）
│   ├── launcher_gui.py      ← ショットを選ぶ GUI（Python / tkinter）
│   ├── launch_shot.bat      ← 環境変数を設定して Houdini を起動（GUI から呼ばれる）
│   └── config.json          ← プロジェクトの置き場所と Houdini のバージョン
├── projects/                ← プロジェクトの置き場所（サンプル：LCH）
│   └── LCH/work/seq010/
│       ├── sh010/scenefiles/houdini/
│       └── sh020/scenefiles/houdini/
├── hsite/                   ← $HSITE（ランチャーが自動で設定）
│   ├── houdini22.0/
│   │   ├── MainMenuCommon.xml   ← メニュー「Advent」
│   │   ├── toolbar/             ← シェルフ「Advent」
│   │   ├── packages/            ← packages（JSON）を置く場所
│   │   ├── scripts/
│   │   └── otls/                ← HDA
│   └── assets/splash/           ← スプラッシュ画像を置く場所
└── examples/packages/       ← packages の記述例
```

## 必要なもの

- Windows
- Houdini（Apprentice / Indie / FX）
- Python 3（PATH に `pythonw` が通っていること）

## セットアップ

1. `launcher/config.json` を自分の環境に合わせて書き換えます。

   ```json
   {
     "proj_root": "projects",
     "houdini_version": "22.0.368"
   }
   ```

   `proj_root` を相対パスで書いた場合は、このリポジトリからの相対パスになります。初期設定では、サンプルプロジェクト `LCH` が入った `projects/` を指しています。自分のプロジェクトフォルダを使う場合は、`D:/Projects/Work` のように絶対パスで書いてください。

2. Houdini のバージョンが 22.0 以外の場合は、`hsite/houdini22.0` のフォルダ名を `houdini<メジャー>.<マイナー>` に合わせて変えてください（例：`houdini21.0`）。

## 使い方

### GUI から起動する

`Launcher.bat` をダブルクリックし、PROJ / SEQ / SHOT を選んで **Launch Houdini** を押します。

- 一覧には `proj_root` 以下の既存フォルダが表示されます。
- コンボボックスに直接入力すれば、新しいショットも指定できます（フォルダは自動で作られます）。

### コマンドから起動する

GUI を使わず、コマンドプロンプトから直接起動することもできます。

```bat
launcher\launch_shot.bat LCH seq010 sh010
```

## 設定される環境変数

| 変数 | 例 |
|---|---|
| `PROJ` / `SEQ` / `SHOT` | `LCH` / `seq010` / `sh010` |
| `JOB` | `<proj_root>/LCH` |
| `HSITE` | `<このリポジトリ>/hsite` |
| `HOUDINI_HIP_DEFAULT_NAME` | `LCH_seq010_sh010_v001.hip` |
| `HOUDINI_SPLASH_MESSAGE` | `PROJ=LCH   SEQ=seq010   SHOT=sh010`（スプラッシュ画面に表示） |

Houdini は次のフォルダで起動するため、保存前の `$HIP` もこのフォルダになります。

```text
<proj_root>/<PROJ>/work/<SEQ>/<SHOT>/scenefiles/houdini
```

## Houdini 内での確認

![Menu and Shelf](docs/images/menu_shelf.png)

- メニューの **Advent > Show Shot Env** で、現在の環境変数を確認できます。
- シェルフ「Advent」は、シェルフの `+` ボタンから追加してください。
  - **OUT Null**：選択した Null ノードを `OUT_<今いるネットワークの名前>` にリネームします（`scripts/python/krm_rename_out_null.py`）。
  - **Shot Env**：現在の環境変数を表示します。

## packages の例

`examples/packages/` に記述例があります。使う場合は `hsite/houdini22.0/packages/` にコピーしてください。

- `splash.json`：スプラッシュ画像を変更します。`hsite/houdini22.0/packages/` に設定済みで、起動時に `hsite/assets/splash/splash.png`（Advent Calendar 用の画像）が表示されます。
- `26_Sample.json`：OS ごとのパスの切り替えと、`hpath` によるツールフォルダの追加の例です。

## 参考

- [Houdini Workflowについて - FX HACK](https://shoheiokazaki.github.io/FXHACK/posts/2021-04-29/)

## ライセンス

[MIT No Attribution（MIT-0）](LICENSE)

クレジット表記なしで、自由に使用・改変・再配布できます。これを土台に、AI を使って自分に合ったランチャーに作り替えてみてください。
