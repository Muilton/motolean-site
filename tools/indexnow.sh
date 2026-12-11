#!/bin/sh
# Tells Bing (and through IndexNow also Yandex, Seznam, Naver) that the site's pages changed.
# Run after every merge into main, once GitHub Pages has published it (a minute or two):
#   sh tools/indexnow.sh
# The key file 2a6a9f891bc95a9edbe7001ca7a05c8e.txt lies in the root of the repository, which is the root of motolean.app,
# so it covers every address of the site. Answer 200 or 202 means accepted.
KEY=2a6a9f891bc95a9edbe7001ca7a05c8e
SITE=https://motolean.app
curl -sS -o /dev/null -w "IndexNow: HTTP %{http_code}\n" -X POST https://api.indexnow.org/indexnow \
  -H 'Content-Type: application/json; charset=utf-8' \
  --data "{\"host\":\"motolean.app\",\"key\":\"$KEY\",\"keyLocation\":\"$SITE/$KEY.txt\",\"urlList\":[\"$SITE/\",\"$SITE/agents/\",\"$SITE/llms.txt\",\"$SITE/llms-full.txt\"]}"
