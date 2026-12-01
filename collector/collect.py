name: collect-senior-news

on:
  schedule:
    # 한국시간 03:30 (UTC 18:30). 깃허브 예약은 늦게 시작할 수 있어 5시 작업 전에 여유를 둔다.
    - cron: "30 18 * * *"
  workflow_dispatch:

permissions:
  contents: write

concurrency:
  group: collect-senior-news
  cancel-in-progress: false

jobs:
  collect:
    runs-on: ubuntu-latest
    timeout-minutes: 25
    steps:
      - uses: actions/checkout@v4

      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"

      - name: 수집 실행
        run: python collector/collect.py

      - name: 결과 저장
        run: |
          git config user.name "news-collector"
          git config user.email "actions@users.noreply.github.com"
          git add data
          if git diff --cached --quiet; then
            echo "변경 없음"
          else
            git commit -m "collect $(TZ=Asia/Seoul date +%F)"
            git push
          fi
