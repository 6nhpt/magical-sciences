#!/usr/bin/env bash
# 文体規約（STYLE.md）の禁止表現を検査する。ヒットがあれば終了コード 1。
set -u
root="$(cd "$(dirname "$0")/.." && pwd)"
patterns="$root/tools/banned_phrases.txt"
targets=("$@")
if [ ${#targets[@]} -eq 0 ]; then
  mapfile -t targets < <(cd "$root" && find . -name '*.qmd' -not -path './_book/*' -not -path './.quarto/*' | sort)
fi
[ ${#targets[@]} -eq 0 ] && { echo "no targets"; exit 0; }
cd "$root"
pat_file="$(mktemp)"
grep -v '^#' "$patterns" | grep -v '^[[:space:]]*$' > "$pat_file"
if grep -n -E -f "$pat_file" "${targets[@]}"; then
  rm -f "$pat_file"; echo "style_lint: banned phrases found" >&2; exit 1
fi
rm -f "$pat_file"; echo "style_lint: ok (${#targets[@]} files)"
