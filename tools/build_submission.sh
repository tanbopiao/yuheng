#!/usr/bin/env bash
# 玉衡参赛合规打包与自检
# 用法：bash tools/build_submission.sh [队伍名] [输出目录]
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TEAM="${1:-元极恒一队}"
OUTDIR="${2:-$ROOT/submission}"
NAME="【华为开发者大赛·智能体创新赛】玉衡-Yuheng.zip"
STAGE="$(mktemp -d)"
trap 'rm -rf "$STAGE"' EXIT

fail() { echo "❌ $*" >&2; exit 1; }
ok()   { echo "✅ $*"; }
warn() { echo "⚠️  $*" >&2; }

# ---------- 1. 必需文件检查 ----------
REQUIRED=(
  "README.md"
  "docs/architecture.md"
  "docs/submission/说明文档.md"
  "docs/submission/码道使用证明.md"
  "docs/submission/视频录制脚本.md"
)
for f in "${REQUIRED[@]}"; do
  [[ -f "$ROOT/$f" ]] || fail "缺少必需文件：$f"
done
ok "必需文件齐全"

PPT="$(find "$ROOT/docs/submission/PPT" -maxdepth 1 -name '*.pptx' 2>/dev/null | head -n 1 || true)"
[[ -n "$PPT" ]] || fail "缺少参赛 PPT（docs/submission/PPT/*.pptx）"
ok "参赛 PPT：$(basename "$PPT")"

# ---------- 2. 白名单收集 ----------
mkdir -p "$STAGE/docs/submission" "$STAGE/PPT" "$STAGE/yuheng" "$STAGE/examples" "$STAGE/tests" "$STAGE/视频" "$STAGE/码道使用证明"
cp "$ROOT/README.md" "$ROOT/LICENSE" "$STAGE/"
cp "$ROOT/docs/architecture.md" "$STAGE/docs/"
cp "$ROOT/docs/submission/"*.md "$STAGE/docs/submission/"
cp "$PPT" "$STAGE/PPT/"
cp "$ROOT/yuheng/"*.py "$STAGE/yuheng/"
cp "$ROOT/examples/"*.py "$STAGE/examples/"
cp "$ROOT/tests/"*.py "$STAGE/tests/"
cp "$ROOT/docs/submission/码道使用证明.md" "$STAGE/码道使用证明/"

# 视频（可选：用户录制后放入 docs/submission/视频/）
VIDEO="$(find "$ROOT/docs/submission/视频" -maxdepth 1 -name '*.mp4' 2>/dev/null | head -n 1 || true)"
if [[ -n "$VIDEO" ]]; then
  cp "$VIDEO" "$STAGE/视频/"
  ok "视频：$(basename "$VIDEO")"
else
  warn "未发现视频（docs/submission/视频/*.mp4）。赛事要求含视频，建议录制后重新打包。"
  echo "（待补录：见 docs/submission/视频录制脚本.md）" > "$STAGE/视频/待补录说明.txt"
fi

# ---------- 3. 黑名单兜底 ----------
BAD=$(find "$STAGE" \( -name '__pycache__' -o -name '*.pyc' -o -name '.env' -o -name '*.token' -o -name '.git' \) -print || true)
[[ -z "$BAD" ]] || { echo "$BAD"; fail "提交包混入禁止文件"; }
ok "黑名单检查通过"

# ---------- 4. 生成清单 ----------
(
  cd "$STAGE"
  find . -type f ! -name 'submission-manifest.txt' -print0 \
    | sort -z | xargs -0 sha256sum > submission-manifest.txt
)
ok "已生成 submission-manifest.txt"

# ---------- 5. 体积与打包 ----------
SIZE_MB=$(du -sm "$STAGE" | awk '{print $1}')
[[ "$SIZE_MB" -le 500 ]] || fail "体积 ${SIZE_MB}MB 超过 500MB 限制"
mkdir -p "$OUTDIR"
rm -f "$OUTDIR/$NAME"
( cd "$STAGE" && zip -Xrq "$OUTDIR/$NAME" . )
ok "已打包：$OUTDIR/$NAME（${SIZE_MB}MB）"

# ---------- 6. 回读自检 ----------
unzip -l "$OUTDIR/$NAME" | grep -qi "PPT" || fail "zip 内未发现 PPT"
unzip -l "$OUTDIR/$NAME" | grep -qi "说明文档" || fail "zip 内未发现说明文档"
unzip -l "$OUTDIR/$NAME" | grep -qi "码道使用证明" || fail "zip 内未发现码道使用证明"
ok "回读自检通过"
echo "🎉 提交包就绪：$OUTDIR/$NAME"