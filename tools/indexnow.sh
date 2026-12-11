#!/bin/sh
# Tells Bing (and through IndexNow also Yandex, Seznam, Naver) that the site's pages changed.
# Run after every merge into main, once GitHub Pages has published it (a minute or two):
#   sh tools/indexnow.sh
# The key file 2a6a9f891bc95a9edbe7001ca7a05c8e.txt lies in the root of the repository, i.e. under /motolean-site/,
# so it covers every address below that path. Answer 200 or 202 means accepted.
KEY=2a6a9f891bc95a9edbe7001ca7a05c8e
SITE=https://muilton.github.io/motolean-site
curl -sS -o /dev/null -w "IndexNow: HTTP %{http_code}\n" -X POST https://api.indexnow.org/indexnow \
  -H 'Content-Type: application/json; charset=utf-8' \
  --data "{\"host\":\"muilton.github.io\",\"key\":\"$KEY\",\"keyLocation\":\"$SITE/$KEY.txt\",\"urlList\":[\"$SITE/\",\"$SITE/agents/\",\"$SITE/llms.txt\",\"$SITE/llms-full.txt\"]}"
