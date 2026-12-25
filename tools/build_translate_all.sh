#!/bin/sh
# Rebuild every script and table the translate-all group (2026-12-25) touches. Run from anywhere: sh tools/build_translate_all.sh
# Needs a complete orig/ (the mini PC copy). Never touches orig/.
set -e
cd "$(dirname "$0")/.."
M="ノベルシステム/システムメニュー"
a() { sh tools/apply_labels.sh "$1" "$2" | tail -4; }
a 000022FF.lsb patch/labels-000022FF.tsv
a "$M/初期化.lsb" "patch/labels-システムメニュー_初期化.tsv"
a "$M/右クリック時.lsb" "patch/labels-システムメニュー_右クリック時.tsv"
for n in 選択時 終了選択時 オプションクローズ時 オプション選択時 オプション待ち時間スライダー変化時 セーブ _セーブ ロード セーブメモ; do
  a "$M/$n.lsb" "patch/labels-$n.tsv"
done
a "ノベルシステム/■オプション_音量調節.lsb" ""
a "ノベルシステム/シナリオ回想/初期化.lsb" "patch/labels-シナリオ回想_初期化.tsv"
a セーブロードメニュー.lsb patch/labels-セーブロードメニュー.tsv
a 00001B6D.lsb patch/labels-00001B6D.tsv
a 000023C1.lsb ""
a 0000227A.lsb patch/labels-0000227A.tsv
SRC_DIR=lns-en-55 sh tools/compile_en.sh 0000001E patch/labels-0000001E.tsv | tail -12
sh tools/compile_en.sh 0000001C patch/labels-0000001C.tsv | tail -12
uv run --no-project --python 3.12 python tools/build_tsv.py シナリオデータベース.tsv リファレンスデータベース.tsv リファレンスターゲット.tsv ルート概要.tsv 裏ルート.tsv \
  事典出来事.tsv 事典物.tsv 事典場所.tsv 人物名簿.tsv 人物/五島絵梨奈.tsv 人物/新村美冬.tsv
uv run --no-project --python 3.12 python tools/build_navidata.py
