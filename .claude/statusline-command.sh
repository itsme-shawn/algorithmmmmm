#!/bin/bash

input=$(cat)

folder=$(echo "$input" | jq -r '.cwd' | xargs basename)
model=$(echo "$input" | jq -r '.model.display_name')
remaining=$(echo "$input" | jq -r '.context_window.remaining_percentage // empty')
cwd=$(echo "$input" | jq -r '.cwd')

git_branch=$(GIT_OPTIONAL_LOCKS=0 git -C "$cwd" symbolic-ref --short HEAD 2>/dev/null)
git_dirty=$(GIT_OPTIONAL_LOCKS=0 git -C "$cwd" status --porcelain 2>/dev/null)

YELLOW='\033[0;33m'
RESET='\033[0m'
GREEN='\033[0;32m'
RED='\033[0;31m'

if [ -n "$remaining" ]; then
    remaining_int=$(echo "$remaining" | cut -d'.' -f1)
    if [ "$remaining_int" -gt 50 ]; then ctx_color="$GREEN"
    elif [ "$remaining_int" -gt 20 ]; then ctx_color="$YELLOW"
    else ctx_color="$RED"
    fi
    ctx_str="${ctx_color}${remaining}%${RESET}"
else
    ctx_str="${GREEN}N/A${RESET}"
fi

if [ -n "$git_branch" ]; then
    if [ -n "$git_dirty" ]; then
        dirty_mark=" ${RED}(*)${RESET}"
    else
        dirty_mark=""
    fi
    branch_str=" 🌿 ${YELLOW}${git_branch}${dirty_mark}${RESET} |"
else
    branch_str=""
fi

printf "📁 ${folder} |${branch_str} 🤖 ${model} | 🧠 ctx ${ctx_str}\n"
