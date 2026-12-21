#!/usr/bin/env python3
"""Fetch today's LeetCode Daily Coding Challenge via the public GraphQL API."""

import html
import json
import re
import sys
import urllib.request
from typing import Any, Dict, Optional

GRAPHQL_URL = "https://leetcode.com/graphql"

DAILY_QUERY = """
query questionOfToday {
  activeDailyCodingChallengeQuestion {
    date
    link
    question {
      questionFrontendId
      title
      titleSlug
      difficulty
      topicTags {
        name
        slug
      }
    }
  }
}
"""

DETAIL_QUERY = """
query questionDetail($titleSlug: String!) {
  question(titleSlug: $titleSlug) {
    questionFrontendId
    title
    titleSlug
    difficulty
    content
    hints
    exampleTestcaseList
    topicTags {
      name
      slug
    }
    codeSnippets {
      lang
      langSlug
      code
    }
  }
}
"""


def graphql_post(query: str, variables: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    payload = json.dumps({"query": query, "variables": variables or {}}).encode("utf-8")
    req = urllib.request.Request(
        GRAPHQL_URL,
        data=payload,
        headers={
            "Content-Type": "application/json",
            "User-Agent": "Mozilla/5.0 (compatible; potd-sync/1.0)",
            "Referer": "https://leetcode.com/problemset/",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    if data.get("errors"):
        raise RuntimeError(f"GraphQL errors: {data['errors']}")
    return data["data"]


def html_to_markdown(raw_html: str) -> str:
    if not raw_html:
        return ""
    text = raw_html
    text = re.sub(r"<pre[^>]*>", "\n```\n", text, flags=re.I)
    text = re.sub(r"</pre>", "\n```\n", text, flags=re.I)
    text = re.sub(r"<code[^>]*>(.*?)</code>", r"`\1`", text, flags=re.I | re.S)
    text = re.sub(r"<strong[^>]*>(.*?)</strong>", r"**\1**", text, flags=re.I | re.S)
    text = re.sub(r"<em[^>]*>(.*?)</em>", r"*\1*", text, flags=re.I | re.S)
    text = re.sub(r"<sup[^>]*>(.*?)</sup>", r"^\1", text, flags=re.I | re.S)
    text = re.sub(r"<li[^>]*>", "\n- ", text, flags=re.I)
    text = re.sub(r"</?(ul|ol|p|div)[^>]*>", "\n", text, flags=re.I)
    text = re.sub(r"<br\s*/?>", "\n", text, flags=re.I)
    text = re.sub(r"<[^>]+>", "", text)
    text = html.unescape(text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def fetch_daily() -> Dict[str, Any]:
    daily = graphql_post(DAILY_QUERY)["activeDailyCodingChallengeQuestion"]
    slug = daily["question"]["titleSlug"]
    detail = graphql_post(DETAIL_QUERY, {"titleSlug": slug})["question"]

    python_snippet = ""
    for snip in detail.get("codeSnippets") or []:
        if snip.get("langSlug") == "python3":
            python_snippet = snip.get("code", "")
            break

    return {
        "date": daily["date"],
        "url": f"https://leetcode.com{daily['link']}",
        "question_id": detail["questionFrontendId"],
        "title": detail["title"],
        "title_slug": detail["titleSlug"],
        "difficulty": detail["difficulty"],
        "topics": detail.get("topicTags") or [],
        "hints": detail.get("hints") or [],
        "examples": detail.get("exampleTestcaseList") or [],
        "python3_starter": python_snippet,
        "description_markdown": html_to_markdown(detail.get("content") or ""),
    }


def main() -> None:
    try:
        result = fetch_daily()
    except Exception as exc:
        print(f"ERROR: Failed to fetch LeetCode daily problem: {exc}", file=sys.stderr)
        sys.exit(1)
    json.dump(result, sys.stdout, indent=2, ensure_ascii=False)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
