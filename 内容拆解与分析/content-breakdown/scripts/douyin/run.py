# -*- coding: utf-8 -*-
"""
抖音爆款拆解器 - 主入口脚本
搜索 → 下载视频 → 转录 → 抓评论 → 保存数据（供AI分析）
"""

import json
import sys
import io
from datetime import datetime
from pathlib import Path

# 修复 Windows 控制台编码问题
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

# =====================================================
# 配置区（由 AI 根据用户输入修改）
# =====================================================
# 关键词列表：AI 基于用户提供的核心关键词，拓展为 5 个相关搜索词
# 示例: KEYWORDS = ["openclaw", "openclaw教程", "openclaw测评", "openclaw怎么用", "openclaw开源"]
KEYWORDS = ["openclaw", "openclaw教程", "openclaw测评", "openclaw怎么用", "openclaw开源"]
VIDEO_URLS = []  # URL 直接分析模式：填入抖音视频 URL 列表，非空时跳过搜索
# 示例: VIDEO_URLS = ["https://www.douyin.com/video/7615202845574302986"]
MAX_VIDEOS = 10  # 最终保留的点赞最高视频数量（去重后取 Top N）
MAX_COMMENTS = 30  # 每个视频抓取多少条评论
SEARCH_PER_KEYWORD = 10  # 每个关键词搜索返回的视频数量

# 抖音 Cookie（从浏览器开发者工具复制）
# 获取方式：打开抖音网页版 → F12 → Application → Cookies → 复制所有 Cookie
DOUYIN_COOKIE = ""  # Cleared for security - use cookie_helper.get_cookie_or_login() at runtime
# =====================================================

sys.path.insert(0, str(Path(__file__).parent))

from douyin_api import search_with_driver, fetch_comments_with_driver
from downloader import init_browser, download_douyin_with_driver, download_douyin
from transcriber import process_video
from subtitle_extractor import try_extract_subtitles
from generate_report import generate_and_save_report
from html_structure_detector import detect_and_report, HTMLStructureDetector
from cookie_helper import get_cookie_or_login

def run(config=None):
    """抖音爆款拆解器主流程，支持外部传参调用"""
    if config:
        keywords = config.get("keywords", KEYWORDS)
        video_urls = config.get("video_urls", VIDEO_URLS)
        max_videos = config.get("max_videos", MAX_VIDEOS)
        max_comments = config.get("max_comments", MAX_COMMENTS)
        search_per_keyword = config.get("search_per_keyword", SEARCH_PER_KEYWORD)
        douyin_cookie = config.get("cookie", DOUYIN_COOKIE)
    else:
        keywords = KEYWORDS
        video_urls = VIDEO_URLS
        max_videos = MAX_VIDEOS
        max_comments = MAX_COMMENTS
        search_per_keyword = SEARCH_PER_KEYWORD
        douyin_cookie = DOUYIN_COOKIE
    
    keywords_list = keywords if isinstance(keywords, list) else [keywords]
    output_dir = Path(__file__).parent / "output" / ("url_analysis" if video_urls else keywords_list[0])

    print("=" * 70)
    print(f"  🎵 抖音爆款拆解器")
    print(f"  关键词({len(keywords_list)}个)：{keywords_list}")
    print(f"  每词搜索：{search_per_keyword} | 去重后保留：Top {max_videos} | 每视频评论数：{max_comments}")
    print("=" * 70)

    # Step 0: 获取 Cookie（优先配置区 → 缓存 → 弹出浏览器登录）
    print(f"\n[Step 0] 获取 Cookie...")
    cookie_string = get_cookie_or_login("douyin", douyin_cookie)
    if not cookie_string:
        print("\n  ✗ 错误：未能获取抖音 Cookie，无法继续")
        return
    # 更新局部变量供后续使用
    douyin_cookie = cookie_string

    output_dir.mkdir(parents=True, exist_ok=True)

    # Step 0: HTML 结构检测（可选，用于检测抖音页面结构变化）
    print(f"\n[Step 0] 检测抖音 HTML 结构变化...")
    try:
        # 使用第一个视频 URL 进行检测（如果有历史记录）
        detector = HTMLStructureDetector(cookie_string=douyin_cookie)
        
        # 检测搜索页面
        print(f"  - 检测搜索页面结构...")
        detector.detect_search_page(keywords_list[0])
        
        # 生成报告
        report_path = detector.save_report(output_dir / "structure_reports")
        print(f"  ✓ 结构检测报告：{report_path}")
        
        # 对比历史并显示变化
        changes = detector.compare_with_history()
        if changes:
            print(f"  ⚠️  检测到 {len(changes)} 处结构变化，请查看报告")
            for change in changes[:3]:  # 只显示前 3 个
                severity = change.get('severity', 'unknown')
                change_type = change.get('type', '')
                print(f"     - [{severity.upper()}] {change_type}")
            if len(changes) > 3:
                print(f"     ... 还有 {len(changes) - 3} 处变化")
        else:
            print(f"  ✓ 未检测到明显结构变化")
        
        # 更新历史记录
        detector.update_history()
        detector.close()
        
    except Exception as detect_error:
        print(f"  ⚠️  结构检测失败：{detect_error}（继续执行主流程）")

    # 初始化浏览器（只登录一次，全程复用）
    print(f"\n[Step 1] 初始化浏览器并登录...")
    driver = init_browser(douyin_cookie)
    print(f"  ✓ 浏览器初始化完成，Cookie 已注入")

    # Step 2: 搜索或 URL 模式（复用浏览器）
    if video_urls:
        # URL 直接分析模式
        print(f"\n[Step 2] URL 直接分析模式：共 {len(video_urls)} 个视频")
        import re
        videos = []
        for url in video_urls:
            # 从 URL 中提取 video_id
            match = re.search(r"/video/(\d+)", url)
            if not match:
                print(f"  ⚠️  跳过无效 URL：{url}")
                continue
            video_id = match.group(1)
            video_info = {
                "title": video_id,  # 暂时使用 video_id 作为 title
                "author": "",
                "url": url,
                "video_id": video_id,
                "like_count": 0,
                "comment_count": 0,
                "share_count": 0,
                "collect_count": 0,
                "play_count": 0,
            }
            videos.append(video_info)
        if not videos:
            print("  ✗ 未找到有效视频 URL")
            driver.quit()
            return
        print(f"  ✓ 找到 {len(videos)} 个视频")
    else:
        # 多关键词搜索模式：逐个关键词搜索 → 合并 → 按标题去重 → 按点赞取 Top N
        print(f"\n[Step 2] 多关键词搜索（{len(keywords_list)} 个关键词）...")
        import time as _time
        all_candidates = []
        for kw_idx, keyword in enumerate(keywords_list, 1):
            print(f"\n  [{kw_idx}/{len(keywords_list)}] 搜索关键词：{keyword}")
            search_result = search_with_driver(driver, keyword, page_size=search_per_keyword)
            keyword_videos = search_result.get("items", [])
            print(f"    ✓ 找到 {len(keyword_videos)} 个视频")
            for video in keyword_videos:
                video["_source_keyword"] = keyword
            all_candidates.extend(keyword_videos)
            if kw_idx < len(keywords_list):
                _time.sleep(2)

        # 按标题去重（保留点赞数更高的那条）
        print(f"\n  合并去重：搜索到 {len(all_candidates)} 条结果")
        seen_titles = {}
        for video in all_candidates:
            title = video.get("title", "").strip()
            if not title:
                continue
            existing = seen_titles.get(title)
            if existing is None or video.get("like_count", 0) > existing.get("like_count", 0):
                seen_titles[title] = video
        unique_videos = list(seen_titles.values())
        print(f"  去重后：{len(unique_videos)} 条唯一视频")

        # 按点赞数排序，取 Top N
        unique_videos.sort(key=lambda video: video.get("like_count", 0), reverse=True)
        videos = unique_videos[:max_videos]

        if not videos:
            print("  ✗ 未找到视频")
            driver.quit()
            return

        print(f"\n  最终选取 Top {len(videos)} 视频：")
    for idx, video in enumerate(videos, 1):
        if video_urls:
            print(f"    {idx}. {video.get('url', '')}")
        else:
            source_keyword = video.get("_source_keyword", "")
            print(f"    {idx}. [{video.get('like_count', 0)} 赞] {video.get('title', '')[:50]} (来源词: {source_keyword})")

    # Step 3-5: 对每个视频执行 下载→转录→评论（复用浏览器实例）
    all_results = []

    for idx, video in enumerate(videos, 1):
        video_id = video.get("video_id", "")
        title = video.get("title", "")
        video_url = video.get("url", "")

        print(f"\n{'─' * 60}")
        print(f"  [{idx}/{len(videos)}] {title[:50]}")
        print(f"{'─' * 60}")

        video_dir = output_dir / f"video_{idx}_{video_id}"
        video_dir.mkdir(parents=True, exist_ok=True)

        video_info = {
            "title": title,
            "author": video.get("author", ""),
            "url": video_url,
            "video_id": video_id,
            "like_count": video.get("like_count", 0),
            "comment_count": video.get("comment_count", 0),
            "share_count": video.get("share_count", 0),
            "collect_count": video.get("collect_count", 0),
            "play_count": video.get("play_count", 0),
        }

        # 下载视频（复用浏览器实例）
        print(f"\n  [2] 下载视频并转录...")
        video_path = download_douyin_with_driver(driver, video_url, video_dir)

        transcript_text = ""
        if video_path:
            transcript_result = process_video(video_dir)
            if transcript_result.get("success"):
                transcript_text = transcript_result.get("transcript", "")
                print(f"    ✓ 转录完成，字数：{len(transcript_text)}")

                # 删除视频文件节省空间
                try:
                    video_path.unlink()
                    print(f"    ✓ 已删除视频文件")
                except Exception:
                    pass
            else:
                print(f"    ✗ 转录失败：{transcript_result.get('error', '')}")
        else:
            print("    ✗ 视频下载失败")

        # Step 3: 抓取评论（复用浏览器）
        print(f"\n  [3] 抓取 {max_comments} 条高赞评论...")
        comments = fetch_comments_with_driver(driver, video_url, max_comments=max_comments)
        print(f"    ✓ 获取 {len(comments)} 条评论")

        for comment_idx, comment in enumerate(comments[:5], 1):
            content = comment.get("content", "")[:50].replace("\n", " ")
            print(f"      {comment_idx}. [{comment.get('like_count', 0)} 赞] {content}")
        if len(comments) > 5:
            print(f"      ... 还有 {len(comments) - 5} 条评论")

        # 保存单个视频数据
        video_result = {
            "video_info": video_info,
            "transcript": transcript_text,
            "comments": comments,
        }
        all_results.append(video_result)

        single_path = video_dir / "data.json"
        with open(single_path, "w", encoding="utf-8") as output_file:
            json.dump(video_result, output_file, ensure_ascii=False, indent=2)

    # 关闭浏览器
    print(f"\n[Step 6] 关闭浏览器...")
    try:
        driver.quit()
        print(f"  ✓ 浏览器已关闭")
    except Exception:
        pass

    # Step 7: 保存汇总数据
    summary = {
        "keyword": keywords_list[0],
        "all_keywords": keywords_list,
        "platform": "douyin",
        "total_videos": len(all_results),
        "max_comments_per_video": max_comments,
        "generated_at": datetime.now().isoformat(),
        "videos": all_results,
    }

    results_path = output_dir / "results.json"
    with open(results_path, "w", encoding="utf-8") as output_file:
        json.dump(summary, output_file, ensure_ascii=False, indent=2)

    # Step 8: 生成分析报告
    print(f"\n[Step 7] 生成爆款分析报告...")
    report_content = None
    try:
        report_path, report_content = generate_and_save_report(str(results_path), str(output_dir))
        print(f"  ✓ 报告已生成：{report_path}")
    except Exception as report_error:
        print(f"  ✗ 报告生成失败：{report_error}")
        report_path = None

    # 将报告内容直接输出到控制台，方便 AI 读取并展示给用户
    if report_content:
        print(f"\n{'=' * 70}")
        print("  📋 以下是完整的分析报告内容：")
        print(f"{'=' * 70}\n")
        print(report_content)
        print(f"\n{'=' * 70}")
        print("  📋 报告内容结束")
        print(f"{'=' * 70}")

    print(f"\n{'=' * 70}")
    print(f"  ✅ 抖音爆款拆解全流程完成！")
    if video_urls:
        print(f"  模式：URL 直接分析")
    else:
        print(f"  关键词：{keywords_list}")
    print(f"  视频数：{len(all_results)}")
    print(f"  数据保存：{results_path}")
    if report_path:
        print(f"  分析报告：{report_path}")
    print(f"{'=' * 70}")
    
    return str(results_path)


if __name__ == "__main__":
    run()