#!/usr/bin/env bash
# 一条命令发布文档站（本地改 → 生成 → 构建 → 提交推送 GitHub → 部署 → 推送搜索引擎）
#
# 用法:
#   ./deploy.sh           完整发布
#   DRY=1 ./deploy.sh     只生成+构建并列出会变更/推送的页面，不提交、不部署、不推送
#
# 顺序遵循项目铁律：所有改动先在本地仓库完成并 push 到 GitHub，服务器只接收构建产物。
set -euo pipefail
cd "$(dirname "$0")"

REMOTE="root@103.81.169.209"
DEST="/var/www/docs.linianai.com"
SITE="https://docs.linianai.com"
DRY="${DRY:-0}"

echo "== 1/5 拉取线上实时价格并构建静态站"
python3 gen_pricing.py
python3 build_docs.py

echo "== 2/5 收集本次变更的页面"
changed=$(git status --porcelain -- site | awk '{print $2}' | grep -E '\.html$' || true)
urls=""
while IFS= read -r f; do
  [ -z "$f" ] && continue
  urls="${urls}${SITE}/${f#site/}"$'\n'
done <<< "$changed"
urls=$(printf '%s' "$urls" | sed '/^$/d')
if [ -z "$urls" ]; then
  echo "   页面无变更（只更新了价格数据时会体现在 pricing.html）"
else
  echo "$urls" | sed 's/^/   /'
fi

if [ "$DRY" = "1" ]; then
  echo "== DRY=1：跳过 commit / 部署 / 推送"
  exit 0
fi

echo "== 3/5 提交并推送 GitHub"
if [ -n "$(git status --porcelain)" ]; then
  git add -A
  git commit -m "docs: 发布站点 $(date +%F)"
  git push
else
  echo "   工作区干净，无需提交"
fi

echo "== 4/5 部署到服务器（只同步构建产物，不删服务器上的验证文件）"
rsync -a site/ "${REMOTE}:${DEST}/"

echo "== 5/5 推送搜索引擎"
if [ -n "$urls" ]; then
  # shellcheck disable=SC2086
  python3 submit_indexnow.py $urls || echo "   IndexNow 推送失败（不影响已部署内容）"
  # shellcheck disable=SC2086
  python3 submit_baidu.py "$SITE" $urls || echo "   百度推送失败（配额或网络问题，次日可重试）"
else
  echo "   没有变更页面，跳过推送"
fi
echo "== 完成：$SITE"
